# مرجع دستورات فروشگاه کوروش استور

## اجرای سرور روی گوشی

    cd ~/shop_project
    source venv/bin/activate
    python manage.py runserver --insecure 0.0.0.0:8000

## ساخت جدول‌های جدید دیتابیس

    python manage.py makemigrations
    python manage.py migrate

## بکاپ کامل

    python3 -c "import tarfile,datetime,os,glob; fs=[f for e in ['*.py','*.md','*.json','*.sqlite3'] for f in glob.glob(e)]; ts=datetime.datetime.now().strftime('%Y%m%d_%H%M'); t=tarfile.open(f'backup/shop_backup_{ts}.tar.gz','w:gz'); [t.add(f) for f in fs]; t.close()"

## آپلود به گیت‌هاب

    git add .
    git commit -m "0توضیح"
    git push origin main

## پنل ادمین

- آدرس: http://127.0.0.1:8000/admin
- نام کاربری: admin
