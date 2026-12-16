فصل ۱: هسته مرکزی و تنظیمات (Core)</h1>

### A. تنظیمات مرکزی (settings.py)

- **INSTALLED_APPS**: shop، jazzmin، admin
- **LANGUAGE_CODE = fa-ir**
- **TIME_ZONE = Asia/Tehran**
- **DEBUG = False** (امنیتی)
- **ALLOWED_HOSTS**: 127.0.0.1، localhost، haft4.ir
- **CSRF_TRUSTED_ORIGINS**: https://haft4.ir
- **MEDIA_URL** و **MEDIA_ROOT** (مسیر عکس‌ها)
- **ZARINPAL_MERCHANT_ID** (حالت تست)
- **JAZZMIN_SETTINGS** (ظاهر پنل ادمین)

### B. مسیریابی (urls.py)

- `/admin/` → پنل مدیریت
- `/` → اتصال به shop.urls
- مسیرهای static و media

### C. اسکریپت مدیریت (manage.py)

اجرای دستورات: runserver، migrate، shell، createsuperuser

### D. رابط‌های سرور (wsgi.py / asgi.py)

نقاط ورودی برای اجرای سایت روی سرور (آینده)

---

<h1 style="color:white; font-size: 1.8em;">