# تحویل به توسعه‌دهنده بعدی (Handoff)

این سند برای این است که هر توسعه‌دهنده یا هوش مصنوعی جدید، در کمتر از ۵ دقیقه بفهمد پروژه کجاست و چه کاری باید انجام دهد.

## وضعیت فعلی (۱۸ دسامبر ۲۰۲۶)
- سایت کاملاً کار می‌کند روی گوشی (127.0.0.1:8000)
- دامنه haft4.ir ثبت شده ولی هنوز به سایت وصل نیست
- درگاه زرین‌پال در حالت تست (Sandbox)
- DEBUG=False (باید با --insecure اجرا شود)
- کاربر ادمین: admin / KooroshAdmin1403

## قدم‌های بعدی (به ترتیب اولویت)
1. S02: انتقال SECRET_KEY به .env
2. S05 تا S08: چک‌لیست رسمی جنگو، میان‌افزارها، آپدیت پکیج‌ها، تغییر آدرس ادمین
3. اتصال دامنه haft4.ir به گوشی (Cloudflare Tunnel)
4. ثبت‌نام در زرین‌پال و اتصال درگاه واقعی
5. S09 تا S12 (بعد از HTTPS)
6. انتقال به هاست/VPS رایگان (Runflare، Koyeb، PythonAnywhere)

## اجرا روی گوشی
cd ~/shop_project
source venv/bin/activate
python manage.py runserver --insecure 0.0.0.0:8000

سپس در مرورگر: http://127.0.0.1:8000
پنل ادمین: http://127.0.0.1:8000/admin

## نکات مهم
- قوانین کار در MY_RULES.md (۱۶ قانون)
- مستندات کامل در README.md (فهرست لینک‌دار)
- گزارش روزانه در DAILY_TASKS.md
- لیست کارهای باز در FIXES_TODO.md (S01 تا S12)
- بکاپ‌ها در پوشه backup/ با نام shop_backup_YYYYMMDD_HHMM.tar.gz
- مرجع بکاپ سالم: backup/LAST_HEALTHY_BACKUP.tar.gz

## ارتباط با گیت‌هاب
git add .
git commit -m "توضیح"
git push origin main
