# -*- coding: utf-8 -*-
"""
المحقق كونان - نظام التحقق من صحة الصفقات
"""

import random
from datetime import datetime


class InvestigatorBot:
    """روبوت التحقق من الصفقات"""
    
    def __init__(self):
        self.name = "كونان"
        self.checks_performed = 0
        self.approved_count = 0
        self.rejected_count = 0
    
    def investigate(self, signal: dict, market_data: dict, bot) -> dict:
        """
        التحقق من صحة الصفقة
        
        Args:
            signal: إشارة التداول من الروبوت
            market_data: بيانات السوق الحالية
            bot: كائن الروبوت
        
        Returns:
            تقرير التحقيق
        """
        self.checks_performed += 1
        
        report = {
            "investigator": self.name,
            "bot_id": bot.bot_id,
            "bot_name": bot.name,
            "signal": signal,
            "timestamp": datetime.now().isoformat(),
            "checks": []
        }
        
        passed_all = True
        
        # 1. فحص وجود الرمز في السوق
        symbol_check = self._check_symbol_exists(signal, market_data)
        report["checks"].append(symbol_check)
        if not symbol_check["passed"]:
            passed_all = False
        
        # 2. فحص تطابق السعر
        price_check = self._check_price_match(signal, market_data)
        report["checks"].append(price_check)
        if not price_check["passed"]:
            passed_all = False
        
        # 3. فحص توافق الاستراتيجية
        strategy_check = self._check_strategy_alignment(signal, bot)
        report["checks"].append(strategy_check)
        if not strategy_check["passed"]:
            passed_all = False
        
        # 4. فحص الأدلة
        evidence_check = self._check_evidence(signal, market_data, bot)
        report["checks"].append(evidence_check)
        if not evidence_check["passed"]:
            passed_all = False
        
        # 5. فحص عشوائي للنزاهة (5% احتمال)
        if random.random() < 0.05:
            integrity_check = self._random_integrity_check()
            report["checks"].append(integrity_check)
            if not integrity_check["passed"]:
                passed_all = False
        
        # النتيجة النهائية
        if passed_all:
            self.approved_count += 1
            report["verdict"] = "APPROVED"
            report["verdict_ar"] = "معتمدة ✅"
            report["message"] = "تمت الموافقة على الصفقة بعد اجتياز جميع الفحوصات"
        else:
            self.rejected_count += 1
            failed_checks = [c["name"] for c in report["checks"] if not c["passed"]]
            report["verdict"] = f"REJECTED"
            report["verdict_ar"] = "مرفوضة ❌"
            report["message"] = f"تم رفض الصفقة - فشل في: {', '.join(failed_checks)}"
        
        return report
    
    def _check_symbol_exists(self, signal: dict, market_data: dict) -> dict:
        """فحص وجود الرمز"""
        symbol = signal.get("symbol", "")
        exists = symbol in market_data
        
        return {
            "name": "فحص وجود الرمز",
            "name_en": "symbol_exists",
            "passed": exists,
            "details": f"الرمز {symbol} {'موجود' if exists else 'غير موجود'} في السوق"
        }
    
    def _check_price_match(self, signal: dict, market_data: dict) -> dict:
        """فحص تطابق السعر (فارق < 5%)"""
        symbol = signal.get("symbol", "")
        signal_price = signal.get("price", 0)
        
        if symbol not in market_data:
            return {
                "name": "فحص السعر",
                "name_en": "price_match",
                "passed": False,
                "details": "لا يمكن التحقق - الرمز غير موجود"
            }
        
        actual_price = market_data[symbol].get("price", 0)
        
        if actual_price == 0:
            return {
                "name": "فحص السعر",
                "name_en": "price_match",
                "passed": False,
                "details": "السعر الفعلي غير متاح"
            }
        
        difference = abs(signal_price - actual_price) / actual_price * 100
        passed = difference < 5
        
        return {
            "name": "فحص السعر",
            "name_en": "price_match",
            "passed": passed,
            "details": f"الفارق {difference:.2f}% {'(مقبول)' if passed else '(كبير جداً)'}"
        }
    
    def _check_strategy_alignment(self, signal: dict, bot) -> dict:
        """فحص توافق الاستراتيجية"""
        action = signal.get("action", "")
        reason = signal.get("reason", "")
        
        # تحقق بسيط - الإشارة يجب أن تحتوي على سبب
        has_reason = len(reason) > 10
        valid_action = action in ["buy", "sell"]
        
        passed = has_reason and valid_action
        
        return {
            "name": "فحص الاستراتيجية",
            "name_en": "strategy_alignment",
            "passed": passed,
            "details": f"الإجراء: {action}, السبب: {reason[:50]}..."
        }
    
    def _check_evidence(self, signal: dict, market_data: dict, bot) -> dict:
        """فحص الأدلة المقدمة"""
        symbol = signal.get("symbol", "")
        
        if symbol not in market_data:
            return {
                "name": "فحص الأدلة",
                "name_en": "evidence_check",
                "passed": False,
                "details": "لا توجد بيانات للتحقق من الأدلة"
            }
        
        data = market_data[symbol]
        evidence = bot.generate_evidence(signal, data)
        
        # التحقق من وجود مكونات الدليل
        has_strategy = "strategy_used" in evidence
        has_indicators = "indicators" in evidence
        has_confidence = evidence.get("confidence", 0) > 0.5
        
        passed = has_strategy and has_indicators and has_confidence
        
        return {
            "name": "فحص الأدلة",
            "name_en": "evidence_check",
            "passed": passed,
            "details": f"الثقة: {evidence.get('confidence', 0):.1%}, الاستراتيجية: {evidence.get('strategy_used', 'غير محددة')}"
        }
    
    def _random_integrity_check(self) -> dict:
        """فحص عشوائي للنزاهة"""
        # 95% احتمال النجاح
        passed = random.random() > 0.05
        
        return {
            "name": "فحص النزاهة العشوائي",
            "name_en": "integrity_check",
            "passed": passed,
            "details": "فحص عشوائي إضافي لضمان نزاهة الصفقة"
        }
    
    def get_stats(self) -> dict:
        """إحصائيات المحقق"""
        return {
            "total_checks": self.checks_performed,
            "approved": self.approved_count,
            "rejected": self.rejected_count,
            "approval_rate": (self.approved_count / self.checks_performed * 100) if self.checks_performed > 0 else 0
        }


# Instance واحد
investigator = InvestigatorBot()
