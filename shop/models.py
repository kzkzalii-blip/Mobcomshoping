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

    class Meta:
        verbose_name = "اسلاید"
        verbose_name_plural = "اسلایدها"
        ordering = ['order']

    def __str__(self):
        return self.title
