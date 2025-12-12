# -*- coding: utf-8 -*-
"""
إدارة المحافظ الشخصية - نظام نسخ الصفقات
"""

import json
import os
from datetime import datetime


class PortfolioManager:
    """إدارة المحافظ الشخصية"""
    
    _instance = None
    DATA_FILE = "data/portfolios.json"
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """تهيئة مدير المحافظ"""
        self.portfolios = {}
        self._ensure_data_dir()
        self._load_data()
    
    def _ensure_data_dir(self):
        """إنشاء مجلد البيانات"""
        os.makedirs("data", exist_ok=True)
    
    def _load_data(self):
        """تحميل البيانات من الملف"""
        try:
            if os.path.exists(self.DATA_FILE):
                with open(self.DATA_FILE, "r", encoding="utf-8") as f:
                    self.portfolios = json.load(f)
        except Exception as e:
            print(f"خطأ في تحميل البيانات: {e}")
            self.portfolios = {}
    
    def _save_data(self):
        """حفظ البيانات"""
        try:
            with open(self.DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.portfolios, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"خطأ في حفظ البيانات: {e}")
    
    def get_portfolio(self, user_id: str = "default") -> dict:
        """جلب محفظة المستخدم"""
        if user_id not in self.portfolios:
            self.portfolios[user_id] = {
                "balance": 100000,  # رصيد افتراضي
                "copied_bots": {},
                "trades": [],
                "created_at": datetime.now().isoformat()
            }
            self._save_data()
        
        return self.portfolios[user_id]
    
    def copy_bot(self, user_id: str, bot_id: str, allocation: float) -> dict:
        """نسخ روبوت مع تخصيص رصيد"""
        portfolio = self.get_portfolio(user_id)
        
        # التحقق من الرصيد
        total_allocated = sum(b["allocation"] for b in portfolio["copied_bots"].values())
        available = portfolio["balance"] - total_allocated
        
        if allocation > available:
            return {"success": False, "message": f"الرصيد المتاح غير كافي ({available:,.0f} ريال)"}
        
        # إضافة الروبوت
        portfolio["copied_bots"][bot_id] = {
            "allocation": allocation,
            "copied_at": datetime.now().isoformat(),
            "trades": 0,
            "pnl": 0.0
        }
        
        self._save_data()
        return {"success": True, "message": "تم نسخ الروبوت بنجاح"}
    
    def remove_bot(self, user_id: str, bot_id: str) -> dict:
        """إزالة روبوت من المحفظة"""
        portfolio = self.get_portfolio(user_id)
        
        if bot_id in portfolio["copied_bots"]:
            del portfolio["copied_bots"][bot_id]
            self._save_data()
            return {"success": True, "message": "تم إزالة الروبوت"}
        
        return {"success": False, "message": "الروبوت غير موجود في المحفظة"}
    
    def record_copied_trade(self, user_id: str, bot_id: str, trade: dict):
        """تسجيل صفقة منسوخة"""
        portfolio = self.get_portfolio(user_id)
        
        if bot_id not in portfolio["copied_bots"]:
            return
        
        # تحديث إحصائيات الروبوت المنسوخ
        portfolio["copied_bots"][bot_id]["trades"] += 1
        
        # إضافة الصفقة
        trade["timestamp"] = datetime.now().isoformat()
        trade["bot_id"] = bot_id
        portfolio["trades"].append(trade)
        
        # الحفاظ على آخر 100 صفقة فقط
        if len(portfolio["trades"]) > 100:
            portfolio["trades"] = portfolio["trades"][-100:]
        
        self._save_data()
    
    def get_portfolio_summary(self, user_id: str = "default") -> dict:
        """ملخص المحفظة"""
        portfolio = self.get_portfolio(user_id)
        
        total_allocated = sum(b["allocation"] for b in portfolio["copied_bots"].values())
        total_pnl = sum(b["pnl"] for b in portfolio["copied_bots"].values())
        
        return {
            "balance": portfolio["balance"],
            "allocated": total_allocated,
            "available": portfolio["balance"] - total_allocated,
            "total_pnl": total_pnl,
            "copied_bots_count": len(portfolio["copied_bots"]),
            "total_trades": len(portfolio["trades"]),
            "copied_bots": portfolio["copied_bots"]
        }


# Instance واحد
portfolio_manager = PortfolioManager()
