from django.contrib import admin
from .models import Category, Product, Order, OrderItem, Slider

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'price', 'stock', 'available', 'created']
    list_filter = ['available', 'created', 'category']
    list_editable = ['price', 'stock', 'available']
    prepopulated_fields = {'slug': ('name',)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'phone', 'address', 'paid', 'created']
    list_filter = ['paid', 'created', 'updated']
    inlines = [OrderItemInline]


from django.utils.html import format_html

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'title', 'subtitle', 'is_active', 'order', 'duration']
    list_editable = ['is_active', 'order']
    list_filter = ['is_active']
    search_fields = ['title', 'subtitle']
    
    fieldsets = (
        ('محتوای اسلاید', {
            'fields': ('title', 'subtitle', 'image'),
            'description': 'متن و عکس اصلی اسلاید را وارد کنید.'
        }),
        ('تنظیمات نمایش', {
            'fields': ('is_active', 'order', 'duration'),
            'description': 'کنترل ترتیب، فعال بودن و مدت زمان نمایش (به میلی‌ثانیه).'
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 80px; height: 50px; object-fit: cover; border-radius: 5px;" />', obj.image.url)
        return "بدون عکس"
    image_preview.short_description = 'پیش‌نمایش'
