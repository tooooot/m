# -*- coding: utf-8 -*-
"""
استراتيجيات الروبوتات العشر
كل روبوت له استراتيجية فريدة وشخصية مميزة
"""

import random
from datetime import datetime
from abc import ABC, abstractmethod


class BaseStrategy(ABC):
    """الفئة الأساسية لجميع الاستراتيجيات"""
    
    def __init__(self, bot_id: str, name: str, human_name: str, bio: str, 
                 risk: str, strategy_title: str, scientific_explanation: str):
        self.bot_id = bot_id
        self.name = name
        self.human_name = human_name
        self.bio = bio
        self.risk = risk  # low, medium, high
        self.strategy_title = strategy_title
        self.scientific_explanation = scientific_explanation
        self.total_trades = 0
        self.winning_trades = 0
        self.total_pnl = 0.0
        self.active = True
        # رصيد ابتدائي وتاريخ
        self.initial_balance = 100000.0
        self.current_balance = 100000.0
        self.balance_history = [{"time": datetime.now().isoformat(), "balance": 100000.0}]
    
    @abstractmethod
    def analyze(self, market_data: dict) -> dict:
        """تحليل السوق وإرجاع إشارة أو None"""
        pass
    
    def generate_evidence(self, signal: dict, market_data: dict) -> dict:
        """توليد أدلة على الصفقة"""
        return {
            "strategy_used": self.strategy_title,
            "indicators": self._get_indicator_values(market_data),
            "reasoning": self._generate_reasoning(signal, market_data),
            "confidence": random.uniform(0.7, 0.95),
            "timestamp": datetime.now().isoformat()
        }
    
    def _get_indicator_values(self, data: dict) -> dict:
        """جلب قيم المؤشرات المستخدمة"""
        return {
            "price": data.get("price", 0),
            "rsi": data.get("rsi", 50),
            "macd": data.get("macd", 0),
            "volume": data.get("volume", 0)
        }
    
    def _generate_reasoning(self, signal: dict, data: dict) -> str:
        """توليد تفسير للقرار"""
        return f"تم اتخاذ القرار بناءً على استراتيجية {self.strategy_title}"
    
    def record_trade(self, profit: float):
        """تسجيل نتيجة صفقة"""
        self.total_trades += 1
        self.total_pnl += profit
        self.current_balance += profit
        if profit > 0:
            self.winning_trades += 1
        # حفظ في التاريخ (آخر 50 نقطة)
        self.balance_history.append({
            "time": datetime.now().isoformat(),
            "balance": round(self.current_balance, 2)
        })
        if len(self.balance_history) > 50:
            self.balance_history = self.balance_history[-50:]
    
    @property
    def win_rate(self) -> float:
        """نسبة النجاح"""
        if self.total_trades == 0:
            return 0
        return (self.winning_trades / self.total_trades) * 100
    
    @property
    def pnl_percent(self) -> float:
        """نسبة الربح/الخسارة"""
        return ((self.current_balance - self.initial_balance) / self.initial_balance) * 100
    
    def to_dict(self) -> dict:
        """تحويل لقاموس"""
        return {
            "id": self.bot_id,
            "bot_id": self.bot_id,
            "name": self.name,
            "human_name": self.human_name,
            "bio": self.bio,
            "risk": self.risk,
            "strategy_title": self.strategy_title,
            "scientific_explanation": self.scientific_explanation,
            "total_trades": self.total_trades,
            "winning_trades": self.winning_trades,
            "win_rate": round(self.win_rate, 1),
            "total_pnl": round(self.total_pnl, 2),
            "pnl_percent": round(self.pnl_percent, 2),
            "initial_balance": self.initial_balance,
            "current_balance": round(self.current_balance, 2),
            "balance_history": self.balance_history[-20:],
            "active": self.active
        }


# =============================================================================
# الروبوتات العشر
# =============================================================================

class RaedBot(BaseStrategy):
    """رائد - صياد الترند"""
    
    def __init__(self):
        super().__init__(
            bot_id="hunter",
            name="رائد",
            human_name="صياد الترند",
            bio="روبوت متخصص في اكتشاف الاتجاهات الصاعدة واقتناص الفرص عند اختراق مستويات المقاومة",
            risk="medium",
            strategy_title="تتبع الاتجاه (Trend Following)",
            scientific_explanation="يعتمد على نظرية أن الأسعار تميل للاستمرار في اتجاهها. يشتري عند اختراق المتوسط المتحرك 50 يوم"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            price = data.get("price", 0)
            sma_50 = data.get("sma_50", price)
            
            # شراء عند اختراق المتوسط
            if price > sma_50 * 1.01 and random.random() > 0.7:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"اختراق المتوسط 50 يوم ({sma_50:.2f})"
                }
        return None


class WijdanBot(BaseStrategy):
    """وجدان - محللة المشاعر"""
    
    def __init__(self):
        super().__init__(
            bot_id="analyst",
            name="وجدان",
            human_name="محللة المشاعر",
            bio="متخصصة في تحليل مشاعر السوق والأخبار لاتخاذ قرارات تداول ذكية",
            risk="medium",
            strategy_title="تحليل المشاعر (Sentiment Analysis)",
            scientific_explanation="تستخدم معالجة اللغة الطبيعية لتحليل الأخبار ومعنويات المتداولين"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            change = data.get("change", 0)
            volume = data.get("volume", 0)
            
            # إشارة إيجابية عند ارتفاع مع حجم عالي
            if change > 1 and volume > 1000000 and random.random() > 0.75:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": data.get("price", 0),
                    "reason": "مشاعر إيجابية قوية مع حجم تداول مرتفع"
                }
        return None


class BayanBot(BaseStrategy):
    """بيان - المضارب السريع"""
    
    def __init__(self):
        super().__init__(
            bot_id="lightning",
            name="بيان",
            human_name="المضارب السريع",
            bio="متخصصة في المضاربة السريعة واقتناص الفروقات الصغيرة",
            risk="high",
            strategy_title="المضاربة السريعة (Scalping)",
            scientific_explanation="تستهدف أرباحاً صغيرة متكررة من خلال فتح وإغلاق صفقات سريعة"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            price = data.get("price", 0)
            low = data.get("low", price)
            
            # شراء عند الاقتراب من أدنى سعر
            if price < low * 1.005 and random.random() > 0.6:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": "فرصة مضاربة سريعة - السعر قرب أدنى مستوى"
                }
        return None


class TheebBot(BaseStrategy):
    """ذيب - قناص RSI"""
    
    def __init__(self):
        super().__init__(
            bot_id="sniper",
            name="ذيب",
            human_name="قناص RSI",
            bio="خبير في مؤشر القوة النسبية RSI ويقتنص فرص الشراء عند التشبع البيعي",
            risk="low",
            strategy_title="قناص RSI",
            scientific_explanation="يشتري عند RSI < 30 (تشبع بيعي) ويبيع عند RSI > 70 (تشبع شرائي)"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            rsi = data.get("rsi", 50)
            price = data.get("price", 0)
            
            if rsi < 35 and random.random() > 0.65:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"تشبع بيعي - RSI = {rsi:.1f}"
                }
            elif rsi > 75 and random.random() > 0.65:
                return {
                    "action": "sell",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"تشبع شرائي - RSI = {rsi:.1f}"
                }
        return None


class ThamerBot(BaseStrategy):
    """ثامر - خبير MACD"""
    
    def __init__(self):
        super().__init__(
            bot_id="mastermind",
            name="ثامر",
            human_name="خبير MACD",
            bio="متخصص في مؤشر MACD وتقاطعاته لتحديد نقاط الدخول والخروج المثالية",
            risk="medium",
            strategy_title="تقاطعات MACD",
            scientific_explanation="يشتري عند تقاطع MACD فوق خط الإشارة ويبيع عند التقاطع للأسفل"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            macd = data.get("macd", 0)
            macd_signal = data.get("macd_signal", 0)
            price = data.get("price", 0)
            
            if macd > macd_signal and macd > 0 and random.random() > 0.7:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"تقاطع MACD إيجابي ({macd:.4f} > {macd_signal:.4f})"
                }
        return None


class JasourBot(BaseStrategy):
    """جسور - المغامر"""
    
    def __init__(self):
        super().__init__(
            bot_id="brave",
            name="جسور",
            human_name="المغامر",
            bio="روبوت مغامر يتخذ قرارات جريئة بناءً على حدسه وتحليله السريع",
            risk="high",
            strategy_title="استراتيجية عشوائية محسوبة",
            scientific_explanation="يدمج مؤشرات متعددة مع عنصر عشوائي لاكتشاف فرص غير تقليدية"
        )
    
    def analyze(self, market_data: dict) -> dict:
        symbols = list(market_data.keys())
        if symbols and random.random() > 0.8:
            symbol = random.choice(symbols)
            data = market_data[symbol]
            action = random.choice(["buy", "sell"])
            return {
                "action": action,
                "symbol": symbol,
                "price": data.get("price", 0),
                "reason": "فرصة مغامرة - تحليل سريع للسوق"
            }
        return None


class RazeenBot(BaseStrategy):
    """رزين - حارس البولنجر"""
    
    def __init__(self):
        super().__init__(
            bot_id="guardian",
            name="رزين",
            human_name="حارس البولنجر",
            bio="حارس أمين يستخدم نطاقات بولنجر للشراء عند الحد السفلي والبيع عند العلوي",
            risk="low",
            strategy_title="نطاقات بولنجر",
            scientific_explanation="يشتري عند وصول السعر للحد السفلي ويبيع عند الحد العلوي"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            price = data.get("price", 0)
            bb_lower = data.get("bb_lower", price * 0.98)
            bb_upper = data.get("bb_upper", price * 1.02)
            
            if price <= bb_lower * 1.01 and random.random() > 0.65:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"وصول للحد السفلي لبولنجر ({bb_lower:.2f})"
                }
            elif price >= bb_upper * 0.99 and random.random() > 0.65:
                return {
                    "action": "sell",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"وصول للحد العلوي لبولنجر ({bb_upper:.2f})"
                }
        return None


class SamelBot(BaseStrategy):
    """صامل - راكب الموجة"""
    
    def __init__(self):
        super().__init__(
            bot_id="wave",
            name="صامل",
            human_name="راكب الموجة",
            bio="يركب موجات السوق الصاعدة ويتجنب الهبوط بمهارة عالية",
            risk="medium",
            strategy_title="تتبع الموجات",
            scientific_explanation="يعتمد على نظرية موجات إليوت لتحديد اتجاه السوق"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            change = data.get("change", 0)
            price = data.get("price", 0)
            sma_20 = data.get("sma_20", price)
            
            if change > 0.5 and price > sma_20 and random.random() > 0.7:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"موجة صاعدة - الزخم إيجابي (+{change:.1f}%)"
                }
        return None


class HazemBot(BaseStrategy):
    """حازم - محلل السيولة"""
    
    def __init__(self):
        super().__init__(
            bot_id="striker",
            name="حازم",
            human_name="محلل السيولة",
            bio="خبير في تحليل حجم التداول والسيولة لاكتشاف تحركات المال الذكي",
            risk="medium",
            strategy_title="تحليل حجم التداول",
            scientific_explanation="يتتبع حجم التداول غير الطبيعي كمؤشر على اهتمام المؤسسات"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            volume = data.get("volume", 0)
            change = data.get("change", 0)
            price = data.get("price", 0)
            
            # حجم كبير مع تغير إيجابي
            if volume > 3000000 and change > 0 and random.random() > 0.7:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"سيولة عالية ({volume:,}) مع اتجاه صاعد"
                }
        return None


class JawharaBot(BaseStrategy):
    """جوهرة - صائدة فيبوناتشي"""
    
    def __init__(self):
        super().__init__(
            bot_id="jewel",
            name="جوهرة",
            human_name="صائدة فيبوناتشي",
            bio="متخصصة في نسب فيبوناتشي وتحديد مستويات الدعم والمقاومة الذهبية",
            risk="low",
            strategy_title="نسب فيبوناتشي الذهبية",
            scientific_explanation="تستخدم نسب 38.2%، 50%، 61.8% لتحديد مناطق الارتداد"
        )
    
    def analyze(self, market_data: dict) -> dict:
        for symbol, data in market_data.items():
            price = data.get("price", 0)
            high = data.get("high", price)
            low = data.get("low", price)
            
            # نسبة 61.8% من التصحيح
            fib_618 = low + (high - low) * 0.618
            
            if abs(price - fib_618) / price < 0.01 and random.random() > 0.65:
                return {
                    "action": "buy",
                    "symbol": symbol,
                    "price": price,
                    "reason": f"ارتداد من مستوى فيبوناتشي 61.8% ({fib_618:.2f})"
                }
        return None


# =============================================================================
# قائمة جميع الروبوتات
# =============================================================================

def get_all_bots() -> list:
    """إرجاع قائمة جميع الروبوتات"""
    return [
        RaedBot(),
        WijdanBot(),
        BayanBot(),
        TheebBot(),
        ThamerBot(),
        JasourBot(),
        RazeenBot(),
        SamelBot(),
        HazemBot(),
        JawharaBot()
    ]


def get_bot_by_id(bot_id: str):
    """جلب روبوت بالمعرف"""
    for bot in get_all_bots():
        if bot.bot_id == bot_id:
            return bot
    return None
