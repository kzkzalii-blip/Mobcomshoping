from django.contrib import admin

from django.utils.html import format_html
from shop.templatetags.persian_numbers import to_persian_words

def format_money(value):
    if value is None or value == "": return "-"
    try:
        formatted = f"{int(value):,}".replace(",", ".")
        return format_html('{}<br><small class="text-muted">{}</small>', formatted, to_persian_words(value))
    except:
        return str(value)

from django.utils.html import format_html
from .templatetags.persian_numbers import to_persian_words
from .models import Category, Product, Order, OrderItem, Slider, Ad, AdCategory, AdAccessCode, AdImage, AdvertiserLedger, MusicTrack
from django.utils import timezone
from datetime import timedelta

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    
    def formatted_price(self, obj):
        return format_money(obj.price)
    formatted_price.short_description = 'قیمت (تومان)'

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'formatted_price', 'stock', 'available', 'created']
    list_filter = ['available', 'created', 'category']
    list_editable = ['stock', 'available']
    prepopulated_fields = {'slug': ('name',)}
    
    def formatted_price(self, obj):
        return format_money(obj.price)
    formatted_price.short_description = 'قیمت (تومان)'

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'phone', 'address', 'total_price', 'paid', 'created']
    list_filter = ['paid', 'created', 'updated']
    inlines = [OrderItemInline]
    
    def total_price(self, obj):
        return format_money(obj.get_total_cost())
    total_price.short_description = 'مبلغ کل'

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'title', 'subtitle', 'is_active', 'order', 'duration']
    list_editable = ['is_active', 'order']
    list_filter = ['is_active']
    search_fields = ['title', 'subtitle']
    fieldsets = (
        ('محتوای اسلاید', {'fields': ('title', 'subtitle', 'image'), 'description': 'متن و عکس اصلی اسلاید را وارد کنید.'}),
        ('تنظیمات نمایش', {'fields': ('is_active', 'order', 'duration'), 'description': 'کنترل ترتیب، فعال بودن و مدت زمان نمایش (به میلی‌ثانیه).'}),
    )
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 80px; height: 50px; object-fit: cover; border-radius: 5px;" />', obj.image.url)
        return "بدون عکس"
    image_preview.short_description = 'پیش‌نمایش'

@admin.register(AdCategory)
class AdCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    
    def formatted_price(self, obj):
        return format_money(obj.price)
    formatted_price.short_description = 'قیمت (تومان)'

class AdImageInline(admin.TabularInline):
    model = AdImage
    extra = 3

class MusicTrackInline(admin.TabularInline):
    model = MusicTrack
    extra = 3

@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'phone', 'is_active', 'created']
    list_filter = ['is_active', 'is_music', 'category']
    inlines = [AdImageInline, MusicTrackInline]
    actions = ['renew_30_days', 'approve_ads']
    
    @admin.action(description='✅ تایید آگهی‌های انتخاب‌شده (فعال‌سازی)')
    def approve_ads(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f'{queryset.count()} آگهی با موفقیت تایید و فعال شد.')

    @admin.action(description='تمدید ۳۰ روزه آگهی‌های انتخاب‌شده')
    def renew_30_days(self, request, queryset):
        for ad in queryset:
            ad.expires_at = timezone.now() + timedelta(days=30)
            ad.renewed_at = timezone.now()
            ad.is_active = True
            ad.save()

@admin.register(AdvertiserLedger)
class AdvertiserLedgerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'phone', 'access_code', 'valid_from', 'expires_at', 'price_display', 'ads_limit', 'ads_count']
    list_filter = ['created', 'expires_at']
    search_fields = ['first_name', 'last_name', 'phone', 'access_code']
    list_editable = ['ads_limit']
    
    fieldsets = (
        ('مشخصات فردی', {'fields': ('first_name', 'last_name', 'phone', 'notes')}),
        ('اطلاعات مالی', {'fields': ('amount_paid',)}),
        ('تنظیمات کد دسترسی', {'fields': ('access_code', 'valid_from', 'expires_at', 'ads_limit', 'ads_count')}),
    )
    
    def price_display(self, obj):
        formatted = f"{int(obj.amount_paid):,}".replace(",", ".")
        return f"{formatted} تومان ({to_persian_words(obj.amount_paid)} تومان)"
    price_display.short_description = 'میزان پرداختی'
