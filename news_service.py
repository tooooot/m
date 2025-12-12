# -*- coding: utf-8 -*-
"""
خدمة الأخبار - جلب أخبار وهمية للعرض
"""

from datetime import datetime, timedelta
import random


class NewsService:
    """خدمة الأخبار"""
    
    def __init__(self):
        self.news_templates = [
            {
                "title": "الراجحي يسجل أرباحاً قياسية في الربع الثالث",
                "symbol": "1120.SR",
                "sentiment": "positive"
            },
            {
                "title": "أرامكو تعلن عن توزيعات أرباح جديدة",
                "symbol": "2222.SR",
                "sentiment": "positive"
            },
            {
                "title": "سابك تتوسع في الأسواق الآسيوية",
                "symbol": "2010.SR",
                "sentiment": "positive"
            },
            {
                "title": "STC تطلق خدمات الجيل الخامس في مناطق جديدة",
                "symbol": "7010.SR",
                "sentiment": "positive"
            },
            {
                "title": "تراجع أسعار النفط يضغط على قطاع الطاقة",
                "symbol": "2222.SR",
                "sentiment": "negative"
            },
            {
                "title": "البنك الأهلي يستحوذ على حصة في شركة تقنية",
                "symbol": "4030.SR",
                "sentiment": "positive"
            },
            {
                "title": "تقلبات في السوق السعودي مع ارتفاع أسعار الفائدة",
                "symbol": "1120.SR",
                "sentiment": "negative"
            },
            {
                "title": "نمو قوي في قطاع البتروكيماويات",
                "symbol": "2010.SR",
                "sentiment": "positive"
            },
        ]
    
    def get_latest_news(self, limit: int = 10) -> list:
        """جلب آخر الأخبار"""
        news = []
        
        for i, template in enumerate(self.news_templates[:limit]):
            # توليد وقت عشوائي في آخر 24 ساعة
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
        
        # ترتيب بالأحدث
        news.sort(key=lambda x: x["published_at"], reverse=True)
        
        return news
    
    def get_news_by_symbol(self, symbol: str) -> list:
        """جلب أخبار سهم معين"""
        all_news = self.get_latest_news(20)
        return [n for n in all_news if n["symbol"] == symbol]


# Instance واحد
news_service = NewsService()
