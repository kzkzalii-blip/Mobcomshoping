# 📚 مستندات پروژه فروشگاه (Mobcomshoping)

به مخزن پروژه فروشگاهی ما خوش آمدید. در این صفحه می‌توانید به تمام بخش‌های کد و مستندات دسترسی داشته باشید.

---

<h1 style="color:white; font-size: 1.8em;">فصل ۱: هسته مدیریت و تنظیمات (The Core Engine)</h1>

<ul>
<li><b>A.</b> <a href="./mobcomshoping/settings.py" style="color:lightblue; font-size:1.2em;">تنظیمات مرکزی جنگو (mobcomshoping/settings.py)</a></li>
<li><b>B.</b> <a href="./mobcomshoping/urls.py" style="color:lightblue; font-size:1.2em;">مسیریابی آدرس‌ها (mobcomshoping/urls.py)</a></li>
<li><b>C.</b> <a href="./manage.py" style="color:lightblue; font-size:1.2em;">اسکریپت مدیریت (manage.py)</a></li>
<li><b>H.</b> <a href="./SHOP_ACTIVITIES.md" style="color:lightblue; font-size:1.2em;">فعالیت‌های فروشگاه (SHOP_ACTIVITIES.md)</a></li>
</ul>

---

<h1 style="color:white; font-size: 1.8em;">فصل ۲: اپلیکیشن فروشگاه (Shop Application)</h1>

<ul>
<li><b>A.</b> <a href="./shop/models.py" style="color:lightblue; font-size:1.2em;">مدل‌های محصولات و دیتابیس (shop/models.py)</a></li>
<li><b>B.</b> <a href="./shop/views.py" style="color:lightblue; font-size:1.2em;">نمایش‌ها و منطق بک‌اند (shop/views.py)</a></li>
<li><b>C.</b> <a href="./shop/admin.py" style="color:lightblue; font-size:1.2em;">پنل مدیریت محصولات (shop/admin.py)</a></li>
</ul>

---

<h1 style="color:white; font-size: 1.8em;">فصل ۳: مستندات و دفترچه‌های پروژه (Documentation)</h1>

<ul>
<li><b>A.</b> <a href="./INTRO.md" style="color:lightblue; font-size:1.2em;">مقدمه و اهداف (INTRO.md)</a></li>
<li><b>B.</b> <a href="./MY_RULES.md" style="color:lightblue; font-size:1.2em;">قوانین پروژه (MY_RULES.md)</a></li>
<li><b>C.</b> <a href="./DAILY_TASKS.md" style="color:lightblue; font-size:1.2em;">کارهای روزانه (DAILY_TASKS.md)</a></li>
<li><b>D.</b> <a href="./FIXES_TODO.md" style="color:lightblue; font-size:1.2em;">دفترچه اصلاحات (FIXES_TODO.md)</a></li>
<li><b>E.</b> <a href="./BACKUP_LEDGER.md" style="color:lightblue; font-size:1.2em;">دفترچه بکاپ‌ها (BACKUP_LEDGER.md)</a></li>
<li><b>F.</b> <a href="./CHANGELOG.md" style="color:lightblue; font-size:1.2em;">دفترچه تغییرات (CHANGELOG.md)</a></li>
<li><b>G.</b> <a href="./COMMAND_REFERENCE.md" style="color:lightblue; font-size:1.2em;">مرجع دستورات (COMMAND_REFERENCE.md)</a></li>
</ul>

---


---

<h1 style="color:white; font-size: 1.8em;">فصل ۴: سیستم پرداخت و سبد خرید (Payment & Cart)</h1>

<ul>
<li><b>A.</b> <a href="./shop/payment.py" style="color:lightblue; font-size:1.2em;">تنظیمات زرین‌پال (shop/payment.py)</a></li>
<li><b>B.</b> <a href="./shop/forms.py" style="color:lightblue; font-size:1.2em;">فرم‌های ثبت سفارش (shop/forms.py)</a></li>
<li><b>C.</b> <a href="./shop/cart.py" style="color:lightblue; font-size:1.2em;">سبد خرید (shop/cart.py)</a></li>
</ul>

---

<h1 style="color:white; font-size: 1.8em;">فصل ۵: اعتبارسنجی و داده‌های کمکی (Validation & Data)</h1>

<ul>
<li><b>A.</b> <a href="./shop/validators.py" style="color:lightblue; font-size:1.2em;">کدهای اعتبارسنجی (shop/validators.py)</a></li>
<li><b>B.</b> <a href="./shop/provinces_data.py" style="color:lightblue; font-size:1.2em;">داده‌های استان‌ها و شهرستان‌ها (shop/provinces_data.py)</a></li>
</ul>


---

<h1 style="color:white; font-size: 1.8em;">فصل ۶: قالب‌ها و ظاهر سایت (Templates & UI)</h1>

<ul>
<li><b>A.</b> <a href="./shop/templates/shop/base.html" style="color:lightblue; font-size:1.2em;">قالب پایه (shop/templates/shop/base.html)</a></li>
<li><b>B.</b> <a href="./shop/templates/shop/product/list.html" style="color:lightblue; font-size:1.2em;">صفحه اصلی محصولات (product/list.html)</a></li>
<li><b>C.</b> <a href="./shop/templates/shop/product/detail.html" style="color:lightblue; font-size:1.2em;">جزئیات محصول (product/detail.html)</a></li>
<li><b>D.</b> <a href="./shop/templates/shop/cart/detail.html" style="color:lightblue; font-size:1.2em;">سبد خرید (cart/detail.html)</a></li>
<li><b>E.</b> <a href="./shop/templates/shop/orders/create.html" style="color:lightblue; font-size:1.2em;">فرم ثبت سفارش (orders/create.html)</a></li>
<li><b>F.</b> <a href="./shop/templates/shop/orders/created.html" style="color:lightblue; font-size:1.2em;">صفحه تشکر (orders/created.html)</a></li>
<li><b>G.</b> <a href="./shop/templates/shop/orders/payment_success.html" style="color:lightblue; font-size:1.2em;">پرداخت موفق (payment_success.html)</a></li>
<li><b>H.</b> <a href="./shop/templates/shop/orders/payment_failed.html" style="color:lightblue; font-size:1.2em;">پرداخت ناموفق (payment_failed.html)</a></li>
<li><b>I.</b> <a href="./shop/templates/shop/ads/list.html" style="color:lightblue; font-size:1.2em;">لیست تبلیغات (ads/list.html)</a></li>
<li><b>J.</b> <a href="./shop/templates/shop/ads/create.html" style="color:lightblue; font-size:1.2em;">ثبت آگهی (ads/create.html)</a></li>
<li><b>K.</b> <a href="./shop/templates/shop/ads/detail.html" style="color:lightblue; font-size:1.2em;">جزئیات آگهی (ads/detail.html)</a></li>
<li><b>L.</b> <a href="./shop/static/shop/css/style.css" style="color:lightblue; font-size:1.2em;">استایل‌های سایت (style.css)</a></li>
</ul>


---

<h1 style="color:white; font-size: 1.8em;">فصل ۷: ابزارها و فیلترها (Utilities)</h1>

<ul>
<li><b>A.</b> <a href="./shop/templatetags/persian_numbers.py" style="color:lightblue; font-size:1.2em;">فیلتر اعداد فارسی (shop/templatetags/persian_numbers.py)</a></li>
<li><b>B.</b> <a href="./shop/templatetags/jalali_date.py" style="color:lightblue; font-size:1.2em;">فیلتر تاریخ شمسی (shop/templatetags/jalali_date.py)</a></li>
</ul>

