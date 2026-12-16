# 🏪 موبایل و کامپیوتر کوروش استور

فروشگاه اینترنتی کامل برای فروش لوازم جانبی موبایل و کامپیوتر، بازی‌های کامپیوتری و میزبانی تبلیغات (املاک، خودرو و...).

## ⚡ اطلاعات سریع

| مورد | مقدار |
|---|---|
| نام تجاری | موبایل و کامپیوتر کوروش استور |
| دامنه | haft4.ir (هفت و چهار بختیاری) |
| مخزن گیت‌هاب | kzkzalii-blip/Mobcomshoping |
| زبان | پایتون ۳.۱۴ |
| فریم‌ورک | جنگو ۶.۱.۴ |
| دیتابیس | SQLite |
| پنل مدیریت | جنگو ادمین + Jazzmin (تیره) |
| درگاه پرداخت | زرین‌پال (حالت تست) |
| وضعیت | آماده، منتظر اتصال دامنه |

## 📚 فهرست فصل‌ها

1. هسته مرکزی و تنظیمات (Core)
2. اپلیکیشن فروشگاه (Shop)
3. بخش تبلیغات (Ads)
4. بهبودهای ظاهری و ابزارها (UI)
5. امنیت (Security)
6. مستندات و دفترچه‌ها (Docs)

---

<h1 style="color:white; font-size: 1.8em;">فصل ۱: هسته مرکزی و تنظیمات (Core)</h1>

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

<h1 style="color:white; font-size: 1.8em;">فصل ۲: اپلیکیشن فروشگاه (Shop)</h1>

### A. مدل‌ها (models.py)

| مدل | توضیح |
|---|---|
| Category | دسته محصولات (name, slug, description) |
| Product | محصول (name, price تومان, image, stock, available) |
| Order | سفارش (نام، ایمیل، استان، شهر، آدرس، کد پستی، کد ملی، تلفن، کد پرداخت، وضعیت) |
| OrderItem | اقلام سفارش (order, product, price, quantity) |
| Slider | اسلاید صفحه اصلی (title, subtitle, image, duration) |

**نکته:** در Product، Slider، AdImage تابع save بازنویسی شده تا عکس خودکار فشرده شود.

### B. ویوها (views.py)

| تابع | کار |
|---|---|
| product_list | لیست + جستجو + مرتب‌سازی + فیلتر دسته |
| product_detail | جزئیات محصول |
| cart_detail / cart_add / cart_remove | سبد خرید |
| order_create | ثبت سفارش + ارسال به زرین‌پال |
| payment_callback | بازگشت از زرین‌پال و تایید |

### C. فرم‌ها (forms.py)

OrderCreateForm با فیلدهای اجباری (به‌جز ایمیل)، لیست کشویی استان/شهر، اعتبارسنجی کد ملی و تلفن.

### D. پنل مدیریت (admin.py)

قیمت فرمت‌شده (با نقطه و حروف)، ویرایش سریع stock، OrderItemInline، پیش‌نمایش اسلاید.

### E. سبد خرید (cart.py)

کلاس Cart بر اساس Session (بدون ثبت‌نام). توابع: add، remove، get_total_price، clear.

### F. اعتبارسنجی (validators.py)

- validate_iranian_national_id: الگوریتم رسمی کد ملی
- validate_iranian_phone: شروع با ۰۹ و ۱۱ رقم

### G. داده‌های جغرافیایی (provinces_data.py)

دیکشنری شامل تمام ۳۱ استان ایران و شهرستان‌های هر کدام.

---

<h1 style="color:white; font-size: 1.8em;">فصل ۳: بخش تبلیغات (Ads - مثل دیوار)</h1>

### A. مدل‌ها

| مدل | توضیح |
|---|---|
| AdCategory | دسته‌بندی تبلیغات (املاک، خودرو،...) |
| Ad | آگهی (category, title, description, image, price, phone, expires_at ۳۰ روز) |
| AdImage | گالری عکس‌های اضافی |
| AdvertiserLedger | دفترچه آگهی‌دهنده (نام، مبلغ پرداختی، ads_limit، ads_count، access_code، valid_from، expires_at، notes) |

### B. ویوها

| تابع | کار |
|---|---|
| ad_list | لیست آگهی‌های فعال غیرمنقضی |
| ad_create | ثبت آگهی با کد دسترسی (اعتبارسنجی بازه تاریخ + ظرفیت + آپلود چند عکس) |
| ad_detail | جزئیات با گالری Modal (دکمه‌های قبلی/بعدی) |

### C. قالب‌ها

- list.html، create.html، detail.html

### D. کد دسترسی و انقضا

- کد: در AdvertiserLedger.access_code
- بازه: valid_from تا expires_at (آزاد)
- محدودیت تعداد: ads_limit (۰ = نامحدود)
- انقضای خودکار آگهی: ۳۰ روز
- تمدید: اکشن «تمدید ۳۰ روزه» در پنل ادمین

---

<h1 style="color:white; font-size: 1.8em;">فصل ۴: بهبودهای ظاهری و ابزارها (UI)</h1>

### A. فیلترهای سفارشی (templatetags/)

| فیلتر | کار |
|---|---|
| to_persian_words | تبدیل عدد به حروف فارسی |
| price_dots | عدد با نقطه فارسی (۲.۵۰۰.۰۰۰) |
| to_jalali | تاریخ میلادی به شمسی |

### B. استایل‌ها (static/shop/css/style.css)

- فونت وزیرمتن
- رنگ تیره (#1a1a2e)
- کارت محصول با hover
- استایل اسلایدر و Modal گالری

### C. قالب‌های اصلی

| فایل | کار |
|---|---|
| base.html | قالب پایه با هدر |
| product/list.html | صفحه اصلی (اسلایدر + تبلیغات + جستجو) |
| product/detail.html | جزئیات محصول |
| cart/detail.html | سبد خرید |
| orders/*.html | مراحل سفارش و پرداخت |

### D. فشرده‌سازی عکس

تابع _compress_image: حداکثر ۱۲۰۰px، کیفیت ۷۰٪، تبدیل RGBA به RGB.

---

<h1 style="color:white; font-size: 1.8em;">فصل ۵: امنیت (Security)</h1>

### A. تنظیمات فعلی

- ✅ DEBUG = False
- ✅ ALLOWED_HOSTS (شامل haft4.ir)
- ✅ CSRF_TRUSTED_ORIGINS
- ✅ میان‌افزارهای امنیتی جنگو
- ⚠️ SECRET_KEY هنوز در settings.py

### B. چک‌لیست S01 تا S12

| کد | عنوان | وضعیت |
|---|---|---|
| S01 | خاموش کردن DEBUG | ✅ انجام شد |
| S02 | انتقال SECRET_KEY به .env | 🔴 شروع نشده |
| S03 | تنظیم ALLOWED_HOSTS | ✅ انجام شد |
| S04 | تنظیم CSRF_TRUSTED_ORIGINS | ✅ انجام شد |
| S05 | چک‌لیست رسمی جنگو | 🔴 شروع نشده |
| S06 | بررسی میان‌افزارها | 🔴 شروع نشده |
| S07 | به‌روزرسانی پکیج‌ها | 🔴 شروع نشده |
| S08 | تغییر آدرس پنل ادمین | 🔴 شروع نشده |
| S09 | اجبار به HTTPS | 🟨 بعد از اتصال دامنه |
| S10 | امن کردن کوکی‌ها | 🟨 بعد از اتصال دامنه |
| S11 | فعال‌سازی HSTS | 🟨 بعد از اتصال دامنه |
| S12 | تست نهایی امنیت | 🟨 بعد از اتصال دامنه |

موارد 🔴 قبل از اتصال دامنه انجام شوند.

---

<h1 style="color:white; font-size: 1.8em;">فصل ۶: مستندات (Documentation)</h1>

### A. قوانین

| فایل | توضیح |
|---|---|
| MY_RULES.md | قوانین پروژه |
| INTRO.md | مقدمه و تاریخچه |
| COMMAND_REFERENCE.md | مرجع دستورات |

### B. گزارش‌ها

| فایل | توضیح |
|---|---|
| DAILY_TASKS.md | کارهای روزانه |
| CHANGELOG.md | تاریخچه تغییرات |
| BACKUP_LEDGER.md | دفترچه بکاپ‌ها |
| PROJECT_REPORT.md | گزارش جامع (Handoff) |

### C. دفترچه‌های تخصصی

| فایل | توضیح |
|---|---|
| FIXES_TODO.md | کارهای باقی‌مانده (S01-S12) |
| SESSIONS.md | خلاصه جلسات |
| PROJECT_HISTORY.md | تاریخچه هفته‌به‌هفته |
| HEALTH_CHECK_LOG.md | چکاپ سلامت |

---

## راهنمای اجرا (How to Run)

### اجرای سرور روی گوشی

برای اجرای محلی:

    cd ~/shop_project
    source venv/bin/activate
    python manage.py runserver --insecure 0.0.0.0:8000

سپس در مرورگر: http://127.0.0.1:8000

نکته: چون DEBUG=False، از --insecure استفاده کن تا CSS نمایش داده شود.

### دستورات پرکاربرد

ساخت جدول جدید دیتابیس:

    python manage.py makemigrations
    python manage.py migrate

آپلود به گیت‌هاب:

    git add .
    git commit -m "توضیح"
    git push origin main

---

## نقشه راه (Roadmap)

### کارهای انجام‌شده

- راه‌اندازی پایتون و جنگو
- مدل‌های محصول، سفارش، اسلاید، تبلیغات
- پنل ادمین فارسی با Jazzmin
- سبد خرید (خرید مهمان)
- درگاه زرین‌پال (حالت تست)
- گیت‌هاب با آپلود خودکار
- ثبت دامنه haft4.ir
- جستجو و فیلتر محصولات
- اسلایدر داینامیک
- بخش تبلیغات با گالری عکس
- تاریخ شمسی، قیمت با نقطه
- فشرده‌سازی خودکار عکس
- S01، S03، S04 امنیتی

### کارهای بعدی (به ترتیب اولویت)

1. تکمیل امنیت: S02، S05، S06، S07، S08
2. اتصال دامنه haft4.ir
3. ثبت‌نام در زرین‌پال و اتصال درگاه واقعی
4. امنیت HTTPS: S09، S10، S11، S12
5. انتقال به هاست/VPS رایگان

---

آخرین به‌روزرسانی: ۱۶ دسامبر ۲۰۲۶
نسخه: 1.0
