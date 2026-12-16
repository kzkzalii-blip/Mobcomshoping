فصل ۲: اپلیکیشن فروشگاه (Shop)</h1>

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

<h1 style="color:white; font-size: 1.8em;">