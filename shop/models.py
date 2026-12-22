
from io import BytesIO
from PIL import Image as PILImage
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.utils import timezone
from datetime import timedelta

def _compress_image(image):
    if not image: return image
    try:
        img = PILImage.open(image)
        if img.width > 1200 or img.height > 1200:
            img.thumbnail((1200, 1200), PILImage.LANCZOS)
            if img.mode in ('RGBA', 'P'): img = img.convert('RGB')
            out = BytesIO()
            img.save(out, format='JPEG', quality=70, optimize=True)
            out.seek(0)
            return InMemoryUploadedFile(out, 'ImageField', f"{image.name.rsplit('.', 1)[0]}.jpg", 'image/jpeg', out.tell(), None)
    except Exception: pass
    return image

def default_expiry():
    return timezone.now() + timedelta(days=30)
from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from .validators import validate_iranian_national_id, validate_iranian_phone

class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="آدرس اینترنتی (انگلیسی)")
    description = models.TextField(blank=True, verbose_name="توضیحات")

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_list_by_category', args=[self.slug])


class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE, verbose_name="دسته‌بندی")
    name = models.CharField(max_length=200, verbose_name="نام محصول")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="آدرس اینترنتی (انگلیسی)")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="قیمت (تومان)")
    image = models.ImageField(upload_to='products/%Y/%m/%d/', blank=True, verbose_name="عکس محصول")
    stock = models.PositiveIntegerField(default=0, verbose_name="موجودی انبار")
    available = models.BooleanField(default=True, verbose_name="موجود در سایت")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated = models.DateTimeField(auto_now=True, verbose_name="آخرین به‌روزرسانی")

    def save(self, *args, **kwargs):
        if not self.pk and self.image: self.image = _compress_image(self.image)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"
        ordering = ['-created']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('shop:product_detail', args=[self.id, self.slug])


class Order(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="نام")
    last_name = models.CharField(max_length=50, verbose_name="نام خانوادگی")
    email = models.EmailField(verbose_name="ایمیل", blank=True)
    phone = models.CharField(max_length=15, verbose_name="شماره تماس", validators=[validate_iranian_phone])
    address = models.CharField(max_length=250, verbose_name="آدرس")
    postal_code = models.CharField(max_length=10, verbose_name="کد پستی")
    province = models.CharField(max_length=100, verbose_name="استان", default="نامشخص")
    city = models.CharField(max_length=100, verbose_name="شهرستان")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")
    updated = models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")
    national_id = models.CharField(max_length=10, verbose_name="کد ملی", default="", validators=[validate_iranian_national_id])
    authority = models.CharField(max_length=50, blank=True, null=True, verbose_name="شناسه پرداخت زرین‌پال")
    paid = models.BooleanField(default=False, verbose_name="پرداخت شده")

    class Meta:
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"
        ordering = ['-created']

    def __str__(self):
        return f'سفارش {self.id}'

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE, verbose_name="سفارش")
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.CASCADE, verbose_name="محصول")
    price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="قیمت")
    quantity = models.PositiveIntegerField(default=1, verbose_name="تعداد")

    class Meta:
        verbose_name = "قلم سفارش"
        verbose_name_plural = "اقلام سفارش"

    def __str__(self):
        return str(self.id)

    def get_cost(self):
        return self.price * self.quantity


class Slider(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان اصلی")
    subtitle = models.CharField(max_length=200, blank=True, verbose_name="زیرعنوان")
    image = models.ImageField(upload_to='sliders/', blank=True, null=True, verbose_name="عکس اسلاید")
    is_active = models.BooleanField(default=True, verbose_name="فعال باشد")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")
    duration = models.PositiveIntegerField(default=4000, verbose_name="مدت زمان نمایش (میلی‌ثانیه)")

    def save(self, *args, **kwargs):
        if not self.pk and self.image: self.image = _compress_image(self.image)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "اسلاید"
        verbose_name_plural = "اسلایدها"
        ordering = ['order']

    def __str__(self):
        return self.title


class AdCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته (مثلاً املاک)")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="آدرس اینترنتی (انگلیسی)")

    class Meta:
        verbose_name = "دسته تبلیغات"
        verbose_name_plural = "دسته‌های تبلیغات"

    def __str__(self):
        return self.name

class Ad(models.Model):
    category = models.ForeignKey(AdCategory, on_delete=models.CASCADE, verbose_name="دسته‌بندی")
    title = models.CharField(max_length=200, verbose_name="عنوان آگهی")
    description = models.TextField(verbose_name="توضیحات")
    image = models.ImageField(upload_to='ads/%Y/%m/%d/', blank=True, null=True, verbose_name="عکس")
    price = models.DecimalField(max_digits=15, decimal_places=0, blank=True, null=True, verbose_name="قیمت (اختیاری)")
    phone = models.CharField(max_length=11, verbose_name="شماره تماس")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")
    is_active = models.BooleanField(default=True, verbose_name="نمایش داده شود")
    link = models.URLField(blank=True, null=True, verbose_name="لینک (اختیاری)")
    is_music = models.BooleanField(default=False, verbose_name="آگهی موزیک")
    expires_at = models.DateTimeField(default=default_expiry, verbose_name="تاریخ انقضا (۳۰ روز)")
    renewed_at = models.DateTimeField(null=True, blank=True, verbose_name="آخرین تمدید")

    class Meta:
        verbose_name = "تبلیغ"
        verbose_name_plural = "تبلیغات"
        ordering = ['-created']

    def save(self, *args, **kwargs):
        if not self.pk and self.image: self.image = _compress_image(self.image)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class AdAccessCode(models.Model):
    code = models.CharField(max_length=20, unique=True, verbose_name="کد دسترسی")
    max_uses = models.PositiveIntegerField(default=3, verbose_name="حداکثر تعداد مجاز ثبت")
    uses_count = models.PositiveIntegerField(default=0, verbose_name="تعداد استفاده‌شده")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ساخت کد")
    valid_from = models.DateTimeField(default=timezone.now, verbose_name="معتبر از تاریخ")
    expires_at = models.DateTimeField(verbose_name="معتبر تا تاریخ")

    class Meta:
        verbose_name = "کد دسترسی تبلیغات"
        verbose_name_plural = "کدهای دسترسی تبلیغات"

    def __str__(self):
        return f"{self.code} ({self.uses_count}/{self.max_uses})"


class AdImage(models.Model):
    ad = models.ForeignKey(Ad, related_name='images', on_delete=models.CASCADE, verbose_name="آگهی")
    image = models.ImageField(upload_to='ads/gallery/%Y/%m/%d/', verbose_name="عکس")


class AdvertiserLedger(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="نام")
    last_name = models.CharField(max_length=100, verbose_name="نام خانوادگی")
    phone = models.CharField(max_length=11, blank=True, verbose_name="شماره تماس")
    amount_paid = models.DecimalField(max_digits=15, decimal_places=0, default=0, verbose_name="میزان پرداختی (تومان)")
    access_code = models.CharField(max_length=20, unique=True, null=True, blank=True, verbose_name="کد دسترسی")
    valid_from = models.DateTimeField(default=timezone.now, verbose_name="معتبر از تاریخ")
    expires_at = models.DateTimeField(default=default_expiry, verbose_name="معتبر تا تاریخ")
    ads_limit = models.PositiveIntegerField(default=0, verbose_name="تعداد مجاز آگهی (0=نامحدود)")
    ads_count = models.PositiveIntegerField(default=0, verbose_name="تعداد ثبت‌شده")
    access_code = models.ForeignKey(AdAccessCode, null=True, blank=True, on_delete=models.SET_NULL, verbose_name="کد دسترسی مرتبط")
    notes = models.TextField(blank=True, verbose_name="یادداشت")
    created = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    class Meta:
        verbose_name = "دفترچه آگهی‌دهنده"
        verbose_name_plural = "دفترچه آگهی‌دهندگان"
        ordering = ['-created']

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.amount_paid} تومان"


class MusicTrack(models.Model):
    ad = models.ForeignKey(Ad, related_name='music_tracks', on_delete=models.CASCADE, verbose_name="آگهی")
    title = models.CharField(max_length=200, verbose_name="عنوان آهنگ")
    audio_file = models.FileField(upload_to='music/audio/%Y/%m/', verbose_name="فایل صوتی")
    cover_image = models.ImageField(upload_to='music/covers/%Y/%m/', blank=True, null=True, verbose_name="کاور آهنگ")
    order = models.PositiveIntegerField(default=0, verbose_name="ترتیب")

    class Meta:
        verbose_name = "آهنگ"
        verbose_name_plural = "آهنگ‌ها"
        ordering = ['order']

    def __str__(self):
        return self.title
