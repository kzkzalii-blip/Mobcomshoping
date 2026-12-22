#!/data/data/com.termux/files/usr/bin/bash
cd ~/shop_project
if ! pgrep -f "manage.py runserver" > /dev/null; then
    source venv/bin/activate
    nohup python manage.py runserver --insecure 0.0.0.0:8000 >> server.log 2>&1 &
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Server was down. Restarted." >> watchdog_shop.log
fi
