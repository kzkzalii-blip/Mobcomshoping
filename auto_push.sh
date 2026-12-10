#!/bin/bash
cd ~/shop_project
source venv/bin/activate
git add .
git commit -m "Auto-commit: $(date +'%Y-%m-%d %H:%M')"
git push origin main
