from django.shortcuts import render, get_object_or_404
from .models import MusicTrack,  AdvertiserLedger,  AdImage,  Category, Product, OrderItem, Order, Slider, Ad, AdCategory, AdAccessCode
from django.utils import timezone
from .forms import OrderCreateForm
from .payment import send_payment_request, verify_payment
from django.urls import reverse
from .provinces_data import PROVINCES_CITIES
import json
from .cart import Cart
from django.views.decorators.http import require_POST
from django.shortcuts import redirect

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    # جستجو
    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    # مرتب‌سازی
    sort_by = request.GET.get('sort', 'newest')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')
    else:
        products = products.order_by('-created')

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    sliders = Slider.objects.filter(is_active=True)
    ads_home = Ad.objects.filter(is_active=True, expires_at__gt=timezone.now())[:4]
    return render(request, 'shop/product/list.html', {
        'ads_home': ads_home,
        'sliders': sliders,
        'category': category,
        'categories': categories,
        'products': products,
        'query': query,
        'sort_by': sort_by,
    })

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'shop/product/detail.html', {'product': product})


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'shop/cart/detail.html', {'cart': cart})

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    override = request.POST.get('override', False) == 'True'
    cart.add(product=product, quantity=quantity, override_quantity=override)
    return redirect('shop:cart_detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('shop:cart_detail')


def order_create(request):
    cart = Cart(request)
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            # ارسال درخواست به زرین‌پال
            callback_url = request.build_absolute_uri(reverse('shop:payment_callback'))
            success, authority_or_error = send_payment_request(
                amount=int(order.get_total_cost()) * 10,
                description=f"سفارش شماره {order.id}",
                callback_url=callback_url,
                order_id=order.id
            )
            
            if success:
                order.authority = authority_or_error
                order.save()
                cart.clear()
                # انتقال کاربر به صفحه پرداخت زرین‌پال (Sandbox)
                payment_url = f"https://sandbox.zarinpal.com/pg/StartPay/{authority_or_error}"
                return redirect(payment_url)
            else:
                # اگر خطا داد، سفارش رو پاک نکن ولی به کاربر ارور بده
                print(f'ZARINPAL ERROR: {authority_or_error}')
                return render(request, 'shop/orders/created.html', {'order': order, 'error': authority_or_error})
    else:
        form = OrderCreateForm()
    return render(request, 'shop/orders/create.html', {'cart': cart, 'form': form, 'provinces_json': json.dumps(PROVINCES_CITIES, ensure_ascii=False)})

def payment_callback(request):
    authority = request.GET.get('Authority')
    status = request.GET.get('Status')
    
    if status != 'OK' or not authority:
        return render(request, 'shop/orders/payment_failed.html', {'error': 'پرداخت توسط کاربر لغو شد یا ناموفق بود.'})
    
    # پیدا کردن سفارش بر اساس Authority (در یک پروژه واقعی باید Authority رو در دیتابیس ذخیره کنیم)
    # برای سادگی در این مرحله، فرض می‌کنیم آخرین سفارش پرداخت نشده است
    order = Order.objects.filter(authority=authority).first()
    if not order:
        return render(request, 'shop/orders/payment_failed.html', {'error': 'سفارشی برای تایید یافت نشد.'})
    
    success, ref_id_or_error = verify_payment(authority, int(order.get_total_cost()) * 10)
    
    if success:
        order.paid = True
        order.save()
        return render(request, 'shop/orders/payment_success.html', {'order': order, 'ref_id': ref_id_or_error})
    else:
        return render(request, 'shop/orders/payment_failed.html', {'error': f'خطا در تایید پرداخت: {ref_id_or_error}'})


def ad_list(request):
    from django.db.models import Q
    ads = Ad.objects.filter(is_active=True, expires_at__gt=timezone.now())
    cat_slug = request.GET.get('cat')
    current_cat = None
    if cat_slug == 'music':
        ads = ads.filter(Q(is_music=True) | Q(category__slug='music'))
        current_cat = 'music'
    elif cat_slug:
        current_cat = cat_slug
        ads = ads.filter(category__slug=cat_slug)
    categories = AdCategory.objects.all()
    return render(request, 'shop/ads/list.html', {
        'ads': ads, 'categories': categories, 'current_cat': current_cat,
    })

def ad_create(request):
    if request.method == 'POST':
        code_str = request.POST.get('access_code')
        try:
            advertiser = AdvertiserLedger.objects.get(access_code__code=code_str)
            now = timezone.now()
            if now < advertiser.valid_from:
                return render(request, 'shop/ads/create.html', {'error': 'این کد هنوز فعال نشده است.'})
            if now > advertiser.expires_at:
                return render(request, 'shop/ads/create.html', {'error': 'کد دسترسی منقضی شده است.'})
            if advertiser.ads_limit > 0 and advertiser.ads_count >= advertiser.ads_limit:
                return render(request, 'shop/ads/create.html', {'error': 'ظرفیت استفاده از این کد پر شده است.'})
            title = request.POST.get('title')
            description = request.POST.get('description')
            phone = request.POST.get('phone')
            category_id = request.POST.get('category')
            price = request.POST.get('price')
            main_image = request.FILES.get('image')
            gallery_images = request.FILES.getlist('gallery_images')
            is_music = request.POST.get('is_music') == 'on'
            ad_link = request.POST.get('link', '').strip() or None
            category = AdCategory.objects.get(id=category_id)
            ad = Ad.objects.create(
                category=category, title=title, description=description,
                phone=phone, price=price if price else None, image=main_image,
                is_music=is_music, link=ad_link
            )
            for img in gallery_images:
                AdImage.objects.create(ad=ad, image=img)
            if is_music:
                for i in range(1, 4):
                    audio = request.FILES.get(f'audio_{i}')
                    cover = request.FILES.get(f'cover_{i}')
                    mtitle = request.POST.get(f'music_title_{i}', '').strip()
                    if audio and audio.size <= 10 * 1024 * 1024:
                        MusicTrack.objects.create(
                            ad=ad, title=mtitle or f'آهنگ {i}',
                            audio_file=audio, cover_image=cover, order=i
                        )
            advertiser.ads_count += 1
            advertiser.save()
            return render(request, 'shop/ads/create.html', {'success': 'آگهی شما با موفقیت ثبت شد! (۳۰ روز اعتبار)'})
        except AdvertiserLedger.DoesNotExist:
            return render(request, 'shop/ads/create.html', {'error': 'کد دسترسی نامعتبر است.'})
    categories = AdCategory.objects.all()
    return render(request, 'shop/ads/create.html', {'categories': categories})

def ad_detail(request, ad_id):
    ad = get_object_or_404(Ad, id=ad_id, expires_at__gt=timezone.now())
    return render(request, 'shop/ads/detail.html', {'ad': ad})

def ad_detail(request, ad_id):
    ad = get_object_or_404(Ad, id=ad_id, expires_at__gt=timezone.now())
    return render(request, 'shop/ads/detail.html', {'ad': ad})


def music_gallery(request):
    music_ads = Ad.objects.filter(is_active=True, is_music=True, expires_at__gt=timezone.now())
    return render(request, 'shop/ads/list.html', {'ads': music_ads, 'is_music_page': True})
