# تاریخچه هفته‌به‌هفته پروژه فروشگاه

## هفته ۱ — ۱۰ تا ۱۳ دسامبر ۲۰۲۶
- راه‌اندازی پروژه جنگو (mobcomshoping)
- ساخت اپلیکیشن shop
- مدل‌های Category، Product، Order، OrderItem، Slider
- سبد خرید (Session، خرید مهمان)
- اتصال به زرین‌پال (Sandbox)
- پنل ادمین با Jazzmin
- ثبت دامنه haft4.ir در ایرنیک
- اسلایدر داینامیک
- جستجو و مرتب‌سازی محصولات
- بخش تبلیغات (Ad، AdCategory، AdImage، AdvertiserLedger)
- تاریخ شمسی، فشرده‌سازی خودکار عکس

## هفته ۲ — ۱۵ تا ۱۸ دسامبر ۲۰۲۶
- شروع امنیت (S01 DEBUG=False، S03 ALLOWED_HOSTS، S04 CSRF)
- بازسازی README به ساختار ۳ فصلی
- افزودن فصل‌های ۴ تا 7 (پرداخت، اعتبارسنجی، قالب‌ها، ابزارها)
- پر کردن CHANGELOG، COMMAND_REFERENCE، SESSIONS، HEALTH_CHECK_LOG، DAILY_FINANCE
- پر کردن PROJECT_MEMORY، SUMMARY
- حذف فایل‌های بی‌ربط (در انتظار)
- به‌روزرسانی BACKUP_LEDGER
- ساخت SHOP_ACTIVITIES.md

## وضعیت فعلی (۱۸ دسامبر ۲۰۲۶)
- سایت کاملاً کار می‌کند (محصولات، سبد، سفارش، پرداخت تستی)
- دامنه haft4.ir آماده اتصال (نیاز به Cloudflare Tunnel)
- S02 (SECRET_KEY به .env) در انتظار
- درگاه زرین‌پال در حالت تست
- هاست اصلی: گوشی (Termux) — انتقال به VPS در آینده
