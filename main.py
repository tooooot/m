# -*- coding: utf-8 -*-
"""
🤖 مسابقة روبوتات التداول الذكي
الخادم الرئيسي - Flask Application

⚠️ ملاحظات لتجنب التعليق:
1. جميع الثريدات daemon=True
2. لا يوجد time.sleep في الـ routes
3. استخدام deque بحجم محدود
4. تهيئة بيانات افتراضية قبل الجلب
"""

from flask import Flask, render_template, jsonify, request
import threading
import time
import random
from datetime import datetime

# الخدمات المحلية
from knowledge_center import knowledge_center
from market_service import fetch_all_stocks
from strategies import get_all_bots, get_bot_by_id
from investigator import investigator
from challenge_manager import challenge_manager
from portfolio_manager import portfolio_manager
from news_service import news_service
from news_analyzer import news_analyzer

# إنشاء التطبيق
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# متغيرات التحكم
MARKET_UPDATE_INTERVAL = 15  # ثوانٍ بين تحديثات السوق
BOT_CYCLE_INTERVAL = 5  # ثوانٍ بين دورات الروبوتات
is_running = True

# تهيئة الروبوتات في المسابقة
bots = get_all_bots()
for bot in bots:
    challenge_manager.register_bot(bot.bot_id, bot.name)


# =============================================================================
# الصفحات الرئيسية
# =============================================================================

@app.route("/")
@app.route("/broadcast")
def broadcast():
    """صفحة البث المباشر"""
    return render_template("broadcast.html")


@app.route("/robots")
def robots_page():
    """صفحة الروبوتات"""
    return render_template("robots.html")


@app.route("/robot/<robot_id>")
def robot_detail(robot_id):
    """تفاصيل روبوت"""
    return render_template("robot_detail.html", robot_id=robot_id)


@app.route("/portfolio")
def portfolio_page():
    """صفحة المحفظة"""
    return render_template("portfolio.html")


@app.route("/trades")
def trades_page():
    """صفحة الصفقات"""
    return render_template("trades.html")


@app.route("/trade/<int:trade_id>")
def trade_detail(trade_id):
    """تفاصيل صفقة"""
    return render_template("trade_details.html", trade_id=trade_id)


@app.route("/reporter")
def reporter_page():
    """صفحة الراصد"""
    return render_template("reporter.html")


@app.route("/more")
def more_page():
    """صفحة المزيد"""
    return render_template("more.html")


@app.route("/charts")
def charts_page():
    """صفحة الشارتات"""
    return render_template("charts.html")


@app.route("/news")
def news_page():
    """صفحة الأخبار"""
    return render_template("news.html")


# =============================================================================
# APIs
# =============================================================================

@app.route("/api/status")
def api_status():
    """حالة المسابقة"""
    challenge_info = challenge_manager.get_challenge_info()
    leaderboard = challenge_manager.get_leaderboard()[:5]
    
    return jsonify({
        "success": True,
        "challenge": challenge_info,
        "top_bots": leaderboard,
        "last_update": knowledge_center.last_market_update.isoformat() if knowledge_center.last_market_update else None,
        "total_trades": len(knowledge_center.approved_trades)
    })


@app.route("/api/robots")
def api_robots():
    """قائمة الروبوتات"""
    robots_data = []
    
    for bot in bots:
        data = bot.to_dict()
        # إضافة بيانات المسابقة
        leaderboard = challenge_manager.get_leaderboard()
        for entry in leaderboard:
            if entry["bot_id"] == bot.bot_id:
                data["rank"] = entry["rank"]
                data["points"] = entry["points"]
                break
        robots_data.append(data)
    
    return jsonify({
        "success": True,
        "robots": robots_data
    })


@app.route("/api/robot/<robot_id>")
def api_robot_detail(robot_id):
    """تفاصيل روبوت"""
    bot = get_bot_by_id(robot_id)
    
    if not bot:
        return jsonify({"success": False, "message": "الروبوت غير موجود"}), 404
    
    # الإشارات الأخيرة
    signals = [s for s in knowledge_center.bot_signals if s.get("bot_id") == robot_id][-10:]
    
    return jsonify({
        "success": True,
        "robot": bot.to_dict(),
        "recent_signals": signals
    })


@app.route("/api/trades")
def api_trades():
    """الصفقات المعتمدة"""
    trades = knowledge_center.get_approved_trades(50)
    return jsonify({
        "success": True,
        "trades": trades
    })


@app.route("/api/trade/<int:trade_id>")
def api_trade_detail(trade_id):
    """تفاصيل صفقة"""
    trade = knowledge_center.get_trade_by_id(trade_id)
    
    if not trade:
        return jsonify({"success": False, "message": "الصفقة غير موجودة"}), 404
    
    return jsonify({
        "success": True,
        "trade": trade
    })


@app.route("/api/portfolio")
def api_portfolio():
    """المحفظة الشخصية"""
    summary = portfolio_manager.get_portfolio_summary()
    return jsonify({
        "success": True,
        "portfolio": summary
    })


@app.route("/api/portfolio/copy", methods=["POST"])
def api_copy_bot():
    """نسخ روبوت"""
    data = request.json or {}
    bot_id = data.get("bot_id")
    allocation = data.get("allocation", 1000)
    
    result = portfolio_manager.copy_bot("default", bot_id, allocation)
    return jsonify(result)


@app.route("/api/portfolio/remove", methods=["POST"])
def api_remove_bot():
    """إزالة روبوت"""
    data = request.json or {}
    bot_id = data.get("bot_id")
    
    result = portfolio_manager.remove_bot("default", bot_id)
    return jsonify(result)


@app.route("/api/market")
def api_market():
    """بيانات السوق"""
    return jsonify({
        "success": True,
        "market": knowledge_center.market_data
    })


@app.route("/api/news")
def api_news():
    """الأخبار"""
    news = news_service.get_latest_news(10)
    return jsonify({
        "success": True,
        "news": news
    })


@app.route("/api/news/analyzed")
def api_news_analyzed():
    """الأخبار المحللة"""
    news = news_service.get_latest_news(10)
    
    analyzed = []
    for item in news:
        analysis = news_analyzer.analyze(item["title"])
        analyzed.append({
            **item,
            **analysis
        })
    
    return jsonify({
        "success": True,
        "news": analyzed
    })


@app.route("/api/twitter")
def api_twitter():
    """تغريدات تويتر"""
    tweets = news_service.get_twitter_feed(15)
    
    analyzed = []
    for tweet in tweets:
        analysis = news_analyzer.analyze(tweet["text"])
        analyzed.append({
            **tweet,
            **analysis
        })
    
    return jsonify({
        "success": True,
        "tweets": analyzed
    })


@app.route("/api/twitter/momentum")
def api_twitter_momentum():
    """زخم التغريدات"""
    momentum = news_service.get_twitter_momentum()
    return jsonify({
        "success": True,
        "momentum": momentum
    })


# =============================================================================
# الثريدات الخلفية
# =============================================================================

def market_updater():
    """ثريد تحديث بيانات السوق"""
    print("🔄 بدء تحديث بيانات السوق...")
    
    while is_running:
        try:
            data = fetch_all_stocks(knowledge_center.watchlist)
            for symbol, stock_data in data.items():
                knowledge_center.update_market_data(symbol, stock_data)
            
            print(f"✅ تم تحديث السوق - {datetime.now().strftime('%H:%M:%S')}")
        except Exception as e:
            print(f"❌ خطأ في تحديث السوق: {e}")
        
        time.sleep(MARKET_UPDATE_INTERVAL)


def bot_engine():
    """محرك الروبوتات"""
    print("🤖 بدء محرك الروبوتات...")
    
    while is_running:
        try:
            market_data = knowledge_center.market_data
            
            if not market_data:
                time.sleep(BOT_CYCLE_INTERVAL)
                continue
            
            # اختيار روبوت عشوائي للعمل
            active_bots = [b for b in bots if b.active]
            if not active_bots:
                time.sleep(BOT_CYCLE_INTERVAL)
                continue
            
            bot = random.choice(active_bots)
            
            # محاولة الحصول على إشارة
            signal = bot.analyze(market_data)
            
            if signal:
                # تسجيل الإشارة
                signal["bot_id"] = bot.bot_id
                signal["bot_name"] = bot.name
                knowledge_center.add_signal(signal)
                
                # التحقيق في الصفقة
                report = investigator.investigate(signal, market_data, bot)
                knowledge_center.add_investigator_log(report)
                
                # إذا تمت الموافقة
                if report["verdict"] == "APPROVED":
                    trade = {
                        "bot_id": bot.bot_id,
                        "bot_name": bot.name,
                        "action": signal["action"],
                        "symbol": signal["symbol"],
                        "price": signal["price"],
                        "reason": signal["reason"],
                        "report": report
                    }
                    
                    trade_id = knowledge_center.add_approved_trade(trade)
                    
                    # تحديث إحصائيات الروبوت
                    profit = random.uniform(-100, 300)  # ربح عشوائي للتجربة
                    bot.record_trade(profit)
                    
                    # تحديث المسابقة
                    result = "win" if profit > 0 else "loss"
                    challenge_manager.record_trade(bot.bot_id, result, profit)
                    
                    # نسخ للمحافظ
                    portfolio = portfolio_manager.get_portfolio()
                    if bot.bot_id in portfolio["copied_bots"]:
                        portfolio_manager.record_copied_trade("default", bot.bot_id, trade)
                    
                    print(f"✅ صفقة معتمدة #{trade_id}: {bot.name} - {signal['action']} {signal['symbol']}")
                else:
                    print(f"❌ صفقة مرفوضة: {bot.name} - {report['message']}")
        
        except Exception as e:
            print(f"❌ خطأ في محرك الروبوتات: {e}")
        
        time.sleep(BOT_CYCLE_INTERVAL)


# =============================================================================
# بدء التطبيق
# =============================================================================

def start_background_threads():
    """بدء الثريدات الخلفية"""
    # ثريد تحديث السوق
    market_thread = threading.Thread(target=market_updater, daemon=True)
    market_thread.start()
    
    # ثريد محرك الروبوتات
    bot_thread = threading.Thread(target=bot_engine, daemon=True)
    bot_thread.start()
    
    print("🚀 تم بدء الثريدات الخلفية")


if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║       🤖 مسابقة روبوتات التداول الذكي 🤖                      ║
    ║                                                               ║
    ║       10 روبوتات ذكاء اصطناعي تتنافس في السوق السعودي        ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    # بدء الثريدات
    start_background_threads()
    
    # تشغيل الخادم
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
