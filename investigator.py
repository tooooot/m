# -*- coding: utf-8 -*-
"""
المحقق كونان - نظام التحقق المتقدم من صحة الصفقات
يقدم أدلة حقيقية مبنية على بيانات السوق الفعلية
"""

from datetime import datetime


class InvestigatorBot:
    """روبوت التحقق من الصفقات مع أدلة حقيقية"""
    
    def __init__(self):
        self.name = "كونان"
        self.checks_performed = 0
        self.approved_count = 0
        self.rejected_count = 0
    
    def investigate(self, signal: dict, market_data: dict, bot) -> dict:
        """التحقق من صحة الصفقة مع أدلة مفصّلة"""
        self.checks_performed += 1
        symbol = signal.get("symbol", "")
        stock_data = market_data.get(symbol, {})
        
        report = {
            "investigator": self.name,
            "bot_id": bot.bot_id,
            "bot_name": bot.name,
            "strategy": bot.strategy_title,
            "signal": signal,
            "timestamp": datetime.now().isoformat(),
            "checks": [],
            "market_snapshot": {},
            "technical_analysis": {},
            "evidence_summary": ""
        }
        
        # لقطة بيانات السوق الحقيقية
        if stock_data:
            report["market_snapshot"] = {
                "symbol": symbol,
                "price": stock_data.get("price", 0),
                "change": stock_data.get("change", 0),
                "volume": stock_data.get("volume", 0),
                "high": stock_data.get("high", 0),
                "low": stock_data.get("low", 0),
                "captured_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            report["technical_analysis"] = {
                "rsi": {
                    "value": stock_data.get("rsi", 50),
                    "interpretation": self._interpret_rsi(stock_data.get("rsi", 50)),
                    "signal": "شراء" if stock_data.get("rsi", 50) < 30 else "بيع" if stock_data.get("rsi", 50) > 70 else "محايد"
                },
                "macd": {
                    "value": stock_data.get("macd", 0),
                    "signal_line": stock_data.get("macd_signal", 0),
                    "interpretation": self._interpret_macd(stock_data.get("macd", 0), stock_data.get("macd_signal", 0)),
                    "signal": "شراء" if stock_data.get("macd", 0) > stock_data.get("macd_signal", 0) else "بيع"
                },
                "bollinger": {
                    "upper": stock_data.get("bb_upper", 0),
                    "lower": stock_data.get("bb_lower", 0),
                    "position": self._get_bollinger_position(stock_data),
                    "signal": self._get_bollinger_signal(stock_data)
                },
                "moving_averages": {
                    "sma_20": stock_data.get("sma_20", 0),
                    "sma_50": stock_data.get("sma_50", 0),
                    "trend": "صاعد" if stock_data.get("price", 0) > stock_data.get("sma_50", 0) else "هابط"
                }
            }
        
        passed_all = True
        
        # 1. فحص وجود السهم وبياناته
        check1 = self._check_symbol_data(signal, stock_data)
        report["checks"].append(check1)
        if not check1["passed"]: passed_all = False
        
        # 2. فحص تطابق السعر مع السوق
        check2 = self._check_price_accuracy(signal, stock_data)
        report["checks"].append(check2)
        if not check2["passed"]: passed_all = False
        
        # 3. فحص توافق الاستراتيجية مع المؤشرات
        check3 = self._check_strategy_indicators(signal, stock_data, bot)
        report["checks"].append(check3)
        if not check3["passed"]: passed_all = False
        
        # 4. فحص منطقية القرار
        check4 = self._check_decision_logic(signal, stock_data, bot)
        report["checks"].append(check4)
        if not check4["passed"]: passed_all = False
        
        # 5. فحص حجم التداول
        check5 = self._check_volume(stock_data)
        report["checks"].append(check5)
        if not check5["passed"]: passed_all = False
        
        # النتيجة النهائية
        if passed_all:
            self.approved_count += 1
            report["verdict"] = "APPROVED"
            report["verdict_ar"] = "معتمدة ✅"
            report["message"] = "تمت الموافقة - جميع الفحوصات ناجحة"
            report["evidence_summary"] = self._generate_evidence_summary(signal, stock_data, bot, True)
        else:
            self.rejected_count += 1
            failed = [c["name"] for c in report["checks"] if not c["passed"]]
            report["verdict"] = "REJECTED"
            report["verdict_ar"] = "مرفوضة ❌"
            report["message"] = f"رفض: فشل في {', '.join(failed)}"
            report["evidence_summary"] = self._generate_evidence_summary(signal, stock_data, bot, False)
        
        return report
    
    def _interpret_rsi(self, rsi):
        if rsi < 30: return f"تشبع بيعي قوي ({rsi:.1f}) - فرصة شراء محتملة"
        elif rsi > 70: return f"تشبع شرائي ({rsi:.1f}) - فرصة بيع محتملة"
        elif rsi < 45: return f"ضعف نسبي ({rsi:.1f}) - ميل للهبوط"
        elif rsi > 55: return f"قوة نسبية ({rsi:.1f}) - ميل للصعود"
        return f"منطقة محايدة ({rsi:.1f})"
    
    def _interpret_macd(self, macd, signal):
        diff = macd - signal
        if diff > 0.1: return f"تقاطع إيجابي قوي (MACD={macd:.4f} > Signal={signal:.4f})"
        elif diff > 0: return f"تقاطع إيجابي (MACD={macd:.4f} > Signal={signal:.4f})"
        elif diff < -0.1: return f"تقاطع سلبي قوي (MACD={macd:.4f} < Signal={signal:.4f})"
        return f"تقاطع سلبي (MACD={macd:.4f} < Signal={signal:.4f})"
    
    def _get_bollinger_position(self, data):
        price = data.get("price", 0)
        upper = data.get("bb_upper", price)
        lower = data.get("bb_lower", price)
        if upper == lower: return "غير محدد"
        position = (price - lower) / (upper - lower) * 100
        return f"{position:.1f}% من النطاق"
    
    def _get_bollinger_signal(self, data):
        price = data.get("price", 0)
        upper = data.get("bb_upper", price * 1.02)
        lower = data.get("bb_lower", price * 0.98)
        if price <= lower * 1.01: return "شراء - عند الحد السفلي"
        elif price >= upper * 0.99: return "بيع - عند الحد العلوي"
        return "محايد - داخل النطاق"
    
    def _check_symbol_data(self, signal, stock_data):
        symbol = signal.get("symbol", "")
        has_data = bool(stock_data)
        has_price = stock_data.get("price", 0) > 0
        passed = has_data and has_price
        
        return {
            "name": "التحقق من بيانات السهم",
            "passed": passed,
            "evidence": {
                "symbol": symbol,
                "data_available": has_data,
                "price_available": has_price,
                "current_price": stock_data.get("price", "غير متاح"),
                "data_source": "yfinance API"
            },
            "details": f"السهم {symbol}: السعر الحالي {stock_data.get('price', 'غير متاح')} ر.س" if passed else f"بيانات السهم {symbol} غير متاحة"
        }
    
    def _check_price_accuracy(self, signal, stock_data):
        signal_price = signal.get("price", 0)
        actual_price = stock_data.get("price", 0)
        
        if actual_price == 0:
            return {"name": "دقة السعر", "passed": False, "evidence": {}, "details": "السعر الفعلي غير متاح"}
        
        diff = abs(signal_price - actual_price)
        diff_percent = (diff / actual_price) * 100
        passed = diff_percent < 5
        
        return {
            "name": "دقة السعر",
            "passed": passed,
            "evidence": {
                "signal_price": signal_price,
                "market_price": actual_price,
                "difference": round(diff, 2),
                "difference_percent": round(diff_percent, 2),
                "tolerance": "5%",
                "timestamp": datetime.now().strftime("%H:%M:%S")
            },
            "details": f"سعر الإشارة: {signal_price:.2f} | سعر السوق: {actual_price:.2f} | الفارق: {diff_percent:.2f}%"
        }
    
    def _check_strategy_indicators(self, signal, stock_data, bot):
        action = signal.get("action", "")
        rsi = stock_data.get("rsi", 50)
        macd = stock_data.get("macd", 0)
        macd_signal = stock_data.get("macd_signal", 0)
        price = stock_data.get("price", 0)
        sma_50 = stock_data.get("sma_50", price)
        
        # تحليل التوافق بين الاستراتيجية والمؤشرات
        indicators_support = 0
        reasons = []
        
        if action == "buy":
            if rsi < 40: 
                indicators_support += 1
                reasons.append(f"RSI منخفض ({rsi:.1f}) يدعم الشراء")
            if macd > macd_signal: 
                indicators_support += 1
                reasons.append("MACD إيجابي يدعم الشراء")
            if price > sma_50: 
                indicators_support += 1
                reasons.append("السعر فوق المتوسط 50 - اتجاه صاعد")
        else:
            if rsi > 60: 
                indicators_support += 1
                reasons.append(f"RSI مرتفع ({rsi:.1f}) يدعم البيع")
            if macd < macd_signal: 
                indicators_support += 1
                reasons.append("MACD سلبي يدعم البيع")
            if price < sma_50: 
                indicators_support += 1
                reasons.append("السعر تحت المتوسط 50 - اتجاه هابط")
        
        passed = indicators_support >= 1
        
        return {
            "name": "توافق المؤشرات",
            "passed": passed,
            "evidence": {
                "strategy": bot.strategy_title,
                "action": action,
                "supporting_indicators": indicators_support,
                "indicator_reasons": reasons,
                "rsi_value": rsi,
                "macd_value": macd,
                "trend": "صاعد" if price > sma_50 else "هابط"
            },
            "details": f"{indicators_support} مؤشرات تدعم القرار: {'; '.join(reasons[:2])}" if reasons else "لا توجد مؤشرات داعمة"
        }
    
    def _check_decision_logic(self, signal, stock_data, bot):
        reason = signal.get("reason", "")
        has_reason = len(reason) > 10
        
        # التحقق من وجود منطق واضح
        logic_keywords = ["اختراق", "تشبع", "تقاطع", "مستوى", "دعم", "مقاومة", "فيبوناتشي", "بولنجر", "RSI", "MACD", "حجم", "سيولة"]
        has_technical_basis = any(kw in reason for kw in logic_keywords)
        
        passed = has_reason and has_technical_basis
        
        return {
            "name": "منطقية القرار",
            "passed": passed,
            "evidence": {
                "reason_provided": reason,
                "has_technical_basis": has_technical_basis,
                "strategy_explanation": bot.scientific_explanation,
                "risk_level": bot.risk
            },
            "details": f"السبب: {reason}" if passed else "القرار يفتقر لأساس تقني واضح"
        }
    
    def _check_volume(self, stock_data):
        volume = stock_data.get("volume", 0)
        min_volume = 100000  # الحد الأدنى للسيولة
        passed = volume >= min_volume
        
        return {
            "name": "فحص السيولة",
            "passed": passed,
            "evidence": {
                "current_volume": volume,
                "minimum_required": min_volume,
                "liquidity_status": "كافية" if passed else "ضعيفة"
            },
            "details": f"حجم التداول: {volume:,} سهم {'(سيولة كافية)' if passed else '(سيولة ضعيفة)'}"
        }
    
    def _generate_evidence_summary(self, signal, stock_data, bot, approved):
        symbol = signal.get("symbol", "")
        action = "شراء" if signal.get("action") == "buy" else "بيع"
        price = stock_data.get("price", 0)
        rsi = stock_data.get("rsi", 50)
        
        if approved:
            return f"""
📊 ملخص الأدلة للصفقة المعتمدة:
━━━━━━━━━━━━━━━━━━━━━━━━━━━
🏷️ السهم: {symbol}
📈 نوع الصفقة: {action}
💰 السعر: {price:.2f} ر.س
🤖 الروبوت: {bot.name} ({bot.strategy_title})

📉 المؤشرات الفنية:
• RSI: {rsi:.1f} - {self._interpret_rsi(rsi)}
• MACD: {stock_data.get('macd', 0):.4f}
• الاتجاه: {'صاعد ↑' if price > stock_data.get('sma_50', price) else 'هابط ↓'}

✅ السبب: {signal.get('reason', '')}
⏰ وقت التحقق: {datetime.now().strftime('%H:%M:%S')}
"""
        else:
            return f"❌ الصفقة مرفوضة - الأدلة غير كافية لـ {action} {symbol}"


# Instance واحد
investigator = InvestigatorBot()
