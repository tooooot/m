# -*- coding: utf-8 -*-
"""
مركز المعرفة - Singleton Pattern
يخزن جميع البيانات المشتركة بين مكونات التطبيق
"""

from collections import deque
from datetime import datetime
import threading


class KnowledgeCenter:
    """Singleton class لتخزين البيانات المركزية"""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """تهيئة البيانات الافتراضية"""
        # أسهم المراقبة
        self.watchlist = [
            "1120.SR",  # الراجحي
            "2222.SR",  # أرامكو
            "2010.SR",  # سابك
            "7010.SR",  # STC
            "4030.SR",  # البنك الأهلي
            "1180.SR",  # الأهلي
        ]
        
        # بيانات السوق الحية
        self.market_data = {}
        self._init_default_market_data()
        
        # سجلات محدودة الحجم لتجنب استهلاك الذاكرة
        self.bot_signals = deque(maxlen=100)
        self.investigator_logs = deque(maxlen=100)
        self.approved_trades = deque(maxlen=200)
        self.news_cache = deque(maxlen=50)
        
        # حالة التحديث
        self.last_market_update = None
        self.last_bot_cycle = None
        
    def _init_default_market_data(self):
        """تهيئة بيانات افتراضية للسوق"""
        default_stocks = {
            "1120.SR": {"name": "الراجحي", "price": 85.50, "change": 1.2, "volume": 5000000},
            "2222.SR": {"name": "أرامكو", "price": 28.30, "change": -0.5, "volume": 15000000},
            "2010.SR": {"name": "سابك", "price": 92.00, "change": 0.8, "volume": 3000000},
            "7010.SR": {"name": "STC", "price": 45.20, "change": 2.1, "volume": 2500000},
            "4030.SR": {"name": "البنك الأهلي", "price": 38.50, "change": -0.3, "volume": 4000000},
            "1180.SR": {"name": "الأهلي", "price": 42.80, "change": 0.6, "volume": 1800000},
        }
        for symbol, data in default_stocks.items():
            self.market_data[symbol] = {
                **data,
                "symbol": symbol,
                "rsi": 50,
                "macd": 0,
                "macd_signal": 0,
                "bb_upper": data["price"] * 1.02,
                "bb_lower": data["price"] * 0.98,
                "sma_20": data["price"],
                "sma_50": data["price"],
                "updated_at": datetime.now().isoformat()
            }
    
    def update_market_data(self, symbol: str, data: dict):
        """تحديث بيانات سهم معين"""
        with self._lock:
            if symbol in self.market_data:
                self.market_data[symbol].update(data)
            else:
                self.market_data[symbol] = data
            self.market_data[symbol]["updated_at"] = datetime.now().isoformat()
            self.last_market_update = datetime.now()
    
    def add_signal(self, signal: dict):
        """إضافة إشارة روبوت"""
        signal["timestamp"] = datetime.now().isoformat()
        self.bot_signals.append(signal)
    
    def add_investigator_log(self, log: dict):
        """إضافة سجل تحقيق"""
        log["timestamp"] = datetime.now().isoformat()
        self.investigator_logs.append(log)
    
    def add_approved_trade(self, trade: dict):
        """إضافة صفقة معتمدة"""
        trade["timestamp"] = datetime.now().isoformat()
        trade["id"] = len(self.approved_trades) + 1
        self.approved_trades.append(trade)
        return trade["id"]
    
    def get_approved_trades(self, limit=50):
        """جلب الصفقات المعتمدة"""
        trades = list(self.approved_trades)
        trades.reverse()  # الأحدث أولاً
        return trades[:limit]
    
    def get_trade_by_id(self, trade_id: int):
        """جلب صفقة بالمعرف"""
        for trade in self.approved_trades:
            if trade.get("id") == trade_id:
                return trade
        return None


# إنشاء instance واحد
knowledge_center = KnowledgeCenter()
