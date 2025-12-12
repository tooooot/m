# -*- coding: utf-8 -*-
"""
خدمة الأخبار - جلب أخبار وتغريدات للعرض
"""

from datetime import datetime, timedelta
import random


class NewsService:
    """خدمة الأخبار والتغريدات"""
    
    def __init__(self):
        self.news_templates = [
            {"title": "الراجحي يسجل أرباحاً قياسية في الربع الثالث", "symbol": "1120.SR", "sentiment": "positive"},
            {"title": "أرامكو تعلن عن توزيعات أرباح جديدة", "symbol": "2222.SR", "sentiment": "positive"},
            {"title": "سابك تتوسع في الأسواق الآسيوية", "symbol": "2010.SR", "sentiment": "positive"},
            {"title": "STC تطلق خدمات الجيل الخامس في مناطق جديدة", "symbol": "7010.SR", "sentiment": "positive"},
            {"title": "تراجع أسعار النفط يضغط على قطاع الطاقة", "symbol": "2222.SR", "sentiment": "negative"},
            {"title": "البنك الأهلي يستحوذ على حصة في شركة تقنية", "symbol": "4030.SR", "sentiment": "positive"},
            {"title": "تقلبات في السوق السعودي مع ارتفاع أسعار الفائدة", "symbol": "1120.SR", "sentiment": "negative"},
            {"title": "نمو قوي في قطاع البتروكيماويات", "symbol": "2010.SR", "sentiment": "positive"},
            {"title": "الإنماء يحقق نمواً في الأرباح بنسبة 15%", "symbol": "1180.SR", "sentiment": "positive"},
            {"title": "تحذيرات من ركود اقتصادي عالمي يؤثر على الأسهم", "symbol": "2222.SR", "sentiment": "negative"},
        ]
        
        # تغريدات تويتر
        self.twitter_templates = [
            {"text": "سهم الراجحي 🚀 صاعد بقوة اليوم! #تداول #الراجحي", "symbol": "1120.SR", "sentiment": "positive", "likes": 245, "retweets": 56},
            {"text": "أرامكو تربح والمستثمرين سعداء 💰 #أرامكو #السوق_السعودي", "symbol": "2222.SR", "sentiment": "positive", "likes": 892, "retweets": 234},
            {"text": "سابك تحت المراقبة.. أداء ضعيف 📉 #سابك", "symbol": "2010.SR", "sentiment": "negative", "likes": 123, "retweets": 45},
            {"text": "STC أفضل سهم للاستثمار طويل المدى 📈 #STC #أسهم", "symbol": "7010.SR", "sentiment": "positive", "likes": 567, "retweets": 189},
            {"text": "الراجحي للقمة! أرباح ممتازة 🔥 #الراجحي #بنوك", "symbol": "1120.SR", "sentiment": "positive", "likes": 334, "retweets": 78},
            {"text": "أرامكو هل يستمر الصعود؟ 🤔 #أرامكو", "symbol": "2222.SR", "sentiment": "neutral", "likes": 445, "retweets": 123},
            {"text": "انخفاض حاد في البنك الأهلي ⚠️ #الأهلي #تحذير", "symbol": "4030.SR", "sentiment": "negative", "likes": 234, "retweets": 89},
            {"text": "الإنماء صفقة اليوم! 💎 #الإنماء #فرصة", "symbol": "1180.SR", "sentiment": "positive", "likes": 678, "retweets": 234},
            {"text": "أرامكو أرباح تاريخية قادمة 🏆 #أرامكو #نفط", "symbol": "2222.SR", "sentiment": "positive", "likes": 1234, "retweets": 456},
            {"text": "الراجحي بداية قوية للأسبوع 💪 #الراجحي", "symbol": "1120.SR", "sentiment": "positive", "likes": 445, "retweets": 112},
            {"text": "سابك تعلن عن مشروع جديد 🏭 #سابك #بتروكيماويات", "symbol": "2010.SR", "sentiment": "positive", "likes": 789, "retweets": 234},
            {"text": "السوق أحمر اليوم 🔴 احذروا! #تداول", "symbol": "2222.SR", "sentiment": "negative", "likes": 567, "retweets": 189},
        ]
    
    def get_latest_news(self, limit: int = 10) -> list:
        """جلب آخر الأخبار"""
        news = []
        
        for i, template in enumerate(self.news_templates[:limit]):
            hours_ago = random.randint(1, 24)
            pub_time = datetime.now() - timedelta(hours=hours_ago)
            
            news.append({
                "id": i + 1,
                "title": template["title"],
                "symbol": template["symbol"],
                "sentiment": template["sentiment"],
                "source": random.choice(["أرقام", "الاقتصادية", "رويترز"]),
                "published_at": pub_time.isoformat(),
                "time_ago": f"منذ {hours_ago} ساعة" if hours_ago < 24 else "منذ يوم"
            })
        
        news.sort(key=lambda x: x["published_at"], reverse=True)
        return news
    
    def get_twitter_feed(self, limit: int = 15) -> list:
        """جلب تغريدات تويتر"""
        tweets = []
        
        for i, template in enumerate(self.twitter_templates[:limit]):
            minutes_ago = random.randint(5, 180)
            
            tweets.append({
                "id": i + 1,
                "text": template["text"],
                "symbol": template["symbol"],
                "sentiment": template["sentiment"],
                "likes": template["likes"] + random.randint(-50, 100),
                "retweets": template["retweets"] + random.randint(-20, 50),
                "source": "تويتر",
                "time_ago": f"منذ {minutes_ago} دقيقة" if minutes_ago < 60 else f"منذ {minutes_ago // 60} ساعة"
            })
        
        return tweets
    
    def get_twitter_momentum(self) -> list:
        """زخم التغريدات - مرتب حسب عدد التغريدات"""
        tweets = self.get_twitter_feed(20)
        
        # تجميع حسب السهم
        momentum = {}
        for t in tweets:
            sym = t["symbol"]
            if sym not in momentum:
                momentum[sym] = {"symbol": sym, "tweets": 0, "likes": 0, "retweets": 0, "positive": 0, "negative": 0, "neutral": 0}
            
            momentum[sym]["tweets"] += 1
            momentum[sym]["likes"] += t["likes"]
            momentum[sym]["retweets"] += t["retweets"]
            
            if t["sentiment"] == "positive":
                momentum[sym]["positive"] += 1
            elif t["sentiment"] == "negative":
                momentum[sym]["negative"] += 1
            else:
                momentum[sym]["neutral"] += 1
        
        # حساب المشاعر الإجمالية
        for sym in momentum:
            m = momentum[sym]
            total = m["positive"] + m["negative"] + m["neutral"]
            if total > 0:
                m["sentiment_score"] = ((m["positive"] - m["negative"]) / total) * 100
                if m["sentiment_score"] > 30:
                    m["overall_sentiment"] = "إيجابي 🟢"
                    m["recommendation"] = "شراء"
                elif m["sentiment_score"] < -30:
                    m["overall_sentiment"] = "سلبي 🔴"
                    m["recommendation"] = "بيع"
                else:
                    m["overall_sentiment"] = "محايد 🟡"
                    m["recommendation"] = "انتظار"
        
        # ترتيب بعدد التغريدات (الأكثر أولاً)
        result = sorted(momentum.values(), key=lambda x: x["tweets"], reverse=True)
        return result


# Instance واحد
news_service = NewsService()
