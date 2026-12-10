import os

structure = {
    "فصل ۱: هسته مدیریت و تنظیمات (The Core Engine)": {
        "A": ("تنظیمات مرکزی جنگو", "mobcomshoping/settings.py"),
        "B": ("مسیریابی آدرس‌ها", "mobcomshoping/urls.py"),
        "C": ("اسکریپت مدیریت", "manage.py")
    },
    "فصل ۲: اپلیکیشن فروشگاه (Shop Application)": {
        "A": ("مدل‌های محصولات و دیتابیس", "shop/models.py"),
        "B": ("نمایش‌ها و منطق بک‌اند", "shop/views.py"),
        "C": ("پنل مدیریت محصولات", "shop/admin.py")
    },
    "فصل ۳: مستندات و دفترچه‌های پروژه (Documentation)": {
        "A": ("مقدمه و اهداف", "INTRO.md"),
        "B": ("قوانین پروژه", "MY_RULES.md"),
        "C": ("کارهای روزانه", "DAILY_TASKS.md"),
        "D": ("دفترچه اصلاحات", "FIXES_TODO.md"),
        "E": ("دفترچه بکاپ‌ها", "BACKUP_LEDGER.md"),
        "F": ("دفترچه تغییرات", "CHANGELOG.md"),
        "G": ("مرجع دستورات", "COMMAND_REFERENCE.md")
    }
}

output_text = "# 📚 مستندات پروژه فروشگاه (Mobcomshoping)\n\n"
output_text += "به مخزن پروژه فروشگاهی ما خوش آمدید. در این صفحه می‌توانید به تمام بخش‌های کد و مستندات دسترسی داشته باشید.\n\n---\n\n"

for chapter, files in structure.items():
    output_text += f'<h1 style="color:white; font-size: 1.8em;">{chapter}</h1>\n\n'
    output_text += '<ul>\n'
    for letter, (fa_name, file_path) in files.items():
        output_text += f'<li><b>{letter}.</b> <a href="./{file_path}" style="color:lightblue; font-size:1.2em;">{fa_name} ({file_path})</a></li>\n'
    output_text += '</ul>\n\n---\n\n'

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(output_text)

print("✅ فایل README.md با استایل و لینک‌های مناسب ساخته شد.")
