فصل ۳: بخش تبلیغات (Ads - مثل دیوار)</h1>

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

<h1 style="color:white; font-size: 1.8em;">