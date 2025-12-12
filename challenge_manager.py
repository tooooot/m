# -*- coding: utf-8 -*-
"""
إدارة المسابقة - تتبع التحديات والنقاط
"""

from datetime import datetime, timedelta


class ChallengeManager:
    """إدارة تحديات المسابقة"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance
    
    def _initialize(self):
        """تهيئة المسابقة"""
        self.challenge_name = "تحدي الأسبوع السعودي"
        self.start_date = datetime.now()
        self.end_date = self.start_date + timedelta(days=5)
        self.is_active = True
        
        # نقاط الروبوتات
        self.leaderboard = {}
        self.excluded_bots = []
    
    def register_bot(self, bot_id: str, bot_name: str):
        """تسجيل روبوت في المسابقة"""
        if bot_id not in self.leaderboard:
            self.leaderboard[bot_id] = {
                "name": bot_name,
                "points": 0,
                "trades": 0,
                "wins": 0,
                "pnl": 0.0
            }
    
    def record_trade(self, bot_id: str, result: str, profit: float):
        """تسجيل نتيجة صفقة"""
        if bot_id not in self.leaderboard:
            return
        
        if bot_id in self.excluded_bots:
            return
        
        self.leaderboard[bot_id]["trades"] += 1
        self.leaderboard[bot_id]["pnl"] += profit
        
        if result == "win":
            self.leaderboard[bot_id]["wins"] += 1
            self.leaderboard[bot_id]["points"] += 10
        elif result == "loss":
            self.leaderboard[bot_id]["points"] -= 5
    
    def exclude_bot(self, bot_id: str):
        """استبعاد روبوت من المسابقة"""
        if bot_id not in self.excluded_bots:
            self.excluded_bots.append(bot_id)
    
    def get_leaderboard(self) -> list:
        """لوحة المتصدرين"""
        sorted_bots = sorted(
            [(k, v) for k, v in self.leaderboard.items() if k not in self.excluded_bots],
            key=lambda x: x[1]["points"],
            reverse=True
        )
        
        result = []
        for rank, (bot_id, data) in enumerate(sorted_bots, 1):
            result.append({
                "rank": rank,
                "bot_id": bot_id,
                **data,
                "win_rate": (data["wins"] / data["trades"] * 100) if data["trades"] > 0 else 0
            })
        
        return result
    
    def get_challenge_info(self) -> dict:
        """معلومات التحدي الحالي"""
        remaining = (self.end_date - datetime.now()).total_seconds()
        days_remaining = max(0, remaining // 86400)
        hours_remaining = max(0, (remaining % 86400) // 3600)
        
        return {
            "name": self.challenge_name,
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
            "is_active": self.is_active,
            "days_remaining": int(days_remaining),
            "hours_remaining": int(hours_remaining),
            "total_bots": len(self.leaderboard),
            "excluded_bots": len(self.excluded_bots)
        }


# Instance واحد
challenge_manager = ChallengeManager()
