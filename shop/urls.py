from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # مسیرهای تبلیغات
    path('ads/', views.ad_list, name='ad_list'),
    path('music/', views.music_gallery, name='music_gallery'),
    path('ads/create/', views.ad_create, name='ad_create'),
    path('ads/<int:ad_id>/', views.ad_detail, name='ad_detail'),
    
    # مسیرهای سبد خرید
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    
    # مسیرهای پرداخت
    path('checkout/', views.order_create, name='order_create'),
    path('payment/callback/', views.payment_callback, name='payment_callback'),
    
    # مسیرهای محصولات
    path('', views.product_list, name='product_list'),
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
]
