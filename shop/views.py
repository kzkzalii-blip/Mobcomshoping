from django.shortcuts import render, get_object_or_404
from .models import Category, Product, OrderItem, Order, Slider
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
    return render(request, 'shop/product/list.html', {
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
