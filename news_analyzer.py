# -*- coding: utf-8 -*-
"""
محلل المشاعر - تحليل الأخبار بدون AraBERT (خفيف وسريع)
"""

import re


class NewsAnalyzer:
    """محلل مشاعر الأخبار"""
    
    def __init__(self):
        # كلمات إيجابية
        self.positive_words = [
            "ارتفاع", "نمو", "أرباح", "توزيعات", "صعود", "إيجابي",
            "تحسن", "زيادة", "استثمار", "توسع", "نجاح", "قوي",
            "ممتاز", "قياسي", "طفرة", "انتعاش", "مكاسب", "تفوق",
            "صفقة", "شراكة", "اتفاقية", "تطوير", "ابتكار"
        ]
        
        # كلمات سلبية
        self.negative_words = [
            "انخفاض", "خسائر", "هبوط", "سلبي", "تراجع", "ضعف",
            "أزمة", "مخاوف", "تحذير", "بيع", "ضغوط", "مخاطر",
            "تعثر", "إفلاس", "ديون", "عجز", "توقف", "إغلاق",
            "غرامة", "مخالفة", "تأخير", "فشل"
        ]
    
    def analyze(self, text: str) -> dict:
        """تحليل نص خبري"""
        if not text:
            return self._neutral_result()
        
        text_lower = text.lower()
        
        # عد الكلمات
        positive_count = sum(1 for word in self.positive_words if word in text)
        negative_count = sum(1 for word in self.negative_words if word in text)
        
        total = positive_count + negative_count
        
        if total == 0:
            return self._neutral_result()
        
        # حساب النتيجة
        score = (positive_count - negative_count) / total
        
        if score > 0.3:
            sentiment = "positive"
            sentiment_ar = "إيجابي"
            confidence = min(0.9, 0.5 + score * 0.4)
        elif score < -0.3:
            sentiment = "negative"
            sentiment_ar = "سلبي"
            confidence = min(0.9, 0.5 + abs(score) * 0.4)
        else:
            sentiment = "neutral"
            sentiment_ar = "محايد"
            confidence = 0.5
        
        recommendation = self._get_recommendation(sentiment, confidence)
        
        return {
            "sentiment": sentiment,
            "sentiment_ar": sentiment_ar,
            "confidence": round(confidence, 2),
            "positive_count": positive_count,
            "negative_count": negative_count,
            "recommendation": recommendation["text"],
            "recommendation_class": recommendation["class"]
        }
    
    def _neutral_result(self) -> dict:
        """نتيجة محايدة"""
        return {
            "sentiment": "neutral",
            "sentiment_ar": "محايد",
            "confidence": 0.5,
            "positive_count": 0,
            "negative_count": 0,
            "recommendation": "انتظار",
            "recommendation_class": "neutral"
        }
    
    def _get_recommendation(self, sentiment: str, confidence: float) -> dict:
        """تحديد التوصية"""
        if sentiment == "positive":
            if confidence > 0.7:
                return {"text": "شراء قوي", "class": "strong-buy"}
            return {"text": "شراء", "class": "buy"}
        elif sentiment == "negative":
            if confidence > 0.7:
                return {"text": "بيع قوي", "class": "strong-sell"}
            return {"text": "بيع", "class": "sell"}
        return {"text": "انتظار", "class": "neutral"}
    
    def analyze_batch(self, texts: list) -> list:
        """تحليل مجموعة من النصوص"""
        return [self.analyze(text) for text in texts]


# Instance واحد
news_analyzer = NewsAnalyzer()
