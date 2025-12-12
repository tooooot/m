# 🚀 دليل نشر تطبيق روبوتات التداول

## 📁 الملفات الجاهزة للنشر

تم إنشاء جميع ملفات النشر:
- `Procfile` - تكوين Render
- `requirements.txt` - المتطلبات
- `runtime.txt` - إصدار Python
- `.gitignore` - الملفات المستثناة

---

## 🔹 الخطوة 1: إنشاء Repository على GitHub

1. افتح https://github.com/new
2. اسم الـ Repository: `trading-robots-v2`
3. اختر **Public**
4. اضغط **Create repository**

---

## 🔹 الخطوة 2: رفع الكود

افتح Terminal في مجلد المشروع `c:\Users\HP\Desktop\Apps\M` ونفذ:

```bash
git remote add origin https://github.com/YOUR_USERNAME/trading-robots-v2.git
git branch -M main
git push -u origin main
```

> استبدل `YOUR_USERNAME` باسم حسابك على GitHub

---

## 🔹 الخطوة 3: النشر على Render.com

1. افتح https://render.com
2. سجل دخول أو أنشئ حساب
3. اضغط **New** → **Web Service**
4. اربط حساب GitHub واختر `trading-robots-v2`
5. الإعدادات:
   - **Name**: `trading-robots`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn main:app --bind 0.0.0.0:$PORT --workers 2 --threads 4`
6. اضغط **Create Web Service**

---

## ✅ بعد النشر

سيكون التطبيق متاحاً على رابط مثل:
```
https://trading-robots.onrender.com
```

---

## 📱 الصفحات المتاحة

| الصفحة | الرابط |
|--------|--------|
| البث المباشر | `/` أو `/broadcast` |
| الروبوتات | `/robots` |
| المحفظة | `/portfolio` |
| الصفقات | `/trades` |
| الشارتات | `/charts` |
| الأخبار | `/news` |
| الراصد | `/reporter` |
| المزيد | `/more` |

---

## 🎉 مبروك!

التطبيق جاهز للاستخدام!
