from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Category, Product, Order, OrderItem
from .validators import validate_iranian_national_id, validate_iranian_phone
from .templatetags.persian_numbers import to_persian_words, price_dots

class TestModels(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="موبایل", slug="mobile")

    def test_category_str(self):
        self.assertEqual(str(self.category), "موبایل")

    def test_product_available_default(self):
        p = Product.objects.create(
            category=self.category, name="گوشی", slug="phone-1",
            price=15000000, stock=5
        )
        self.assertTrue(p.available)
        self.assertEqual(p.stock, 5)

    def test_order_total_cost(self):
        order = Order.objects.create(
            first_name="علی", last_name="رضایی",
            phone="09123456789", address="تهران",
            city="تهران", postal_code="1234567890",
            national_id="0013542419"
        )
        p = Product.objects.create(
            category=self.category, name="محصول", slug="p-1",
            price=1000000, stock=10
        )
        OrderItem.objects.create(order=order, product=p, price=1000000, quantity=3)
        self.assertEqual(order.get_total_cost(), 3000000)

class TestValidators(TestCase):
    def test_national_id_valid(self):
        try:
            validate_iranian_national_id("0013542419")
        except ValidationError:
            self.fail("کد ملی معتبر رد شد")

    def test_national_id_invalid(self):
        with self.assertRaises(ValidationError):
            validate_iranian_national_id("1234567890")

    def test_national_id_wrong_length(self):
        with self.assertRaises(ValidationError):
            validate_iranian_national_id("12345")

    def test_phone_valid(self):
        try:
            validate_iranian_phone("09123456789")
        except ValidationError:
            self.fail("شماره معتبر رد شد")

    def test_phone_invalid(self):
        with self.assertRaises(ValidationError):
            validate_iranian_phone("12345678901")

class TestFilters(TestCase):
    def test_persian_words_250k(self):
        result = to_persian_words(250000)
        self.assertIn("دویست", result)
        self.assertIn("پنجاه", result)
        self.assertIn("هزار", result)

    def test_persian_words_zero(self):
        self.assertEqual(to_persian_words(0), "صفر")

    def test_price_dots(self):
        self.assertEqual(price_dots(2500000), "۲.۵۰۰.۰۰۰")

    def test_price_dots_small(self):
        self.assertEqual(price_dots(500), "۵۰۰")

from django.test import Client
from django.urls import reverse
from .models import AdCategory, AdvertiserLedger, AdAccessCode
from django.utils import timezone
from datetime import timedelta

class TestViews(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name="دسته", slug="cat-1")
        self.product = Product.objects.create(
            category=self.category, name="محصول تست", slug="test-p",
            price=500000, stock=10, available=True
        )

    def test_product_list_200(self):
        response = self.client.get(reverse('shop:product_list'))
        self.assertEqual(response.status_code, 200)

    def test_product_detail_200(self):
        url = reverse('shop:product_detail', args=[self.product.id, self.product.slug])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_cart_empty_200(self):
        response = self.client.get(reverse('shop:cart_detail'))
        self.assertEqual(response.status_code, 200)

    def test_cart_add_redirect(self):
        url = reverse('shop:cart_add', args=[self.product.id])
        response = self.client.post(url, {'quantity': 1})
        self.assertEqual(response.status_code, 302)

    def test_cart_add_then_show(self):
        self.client.post(reverse('shop:cart_add', args=[self.product.id]), {'quantity': 2})
        response = self.client.get(reverse('shop:cart_detail'))
        self.assertContains(response, "محصول تست")

    def test_ad_list_200(self):
        response = self.client.get(reverse('shop:ad_list'))
        self.assertEqual(response.status_code, 200)

class TestAdAccess(TestCase):
    def setUp(self):
        self.client = Client()
        self.ad_cat = AdCategory.objects.create(name="املاک", slug="real-estate")

    def test_ad_create_invalid_code(self):
        response = self.client.post(reverse('shop:ad_create'), {
            'access_code': 'INVALID',
            'category': self.ad_cat.id,
            'title': 'تست',
            'description': 'تست',
            'phone': '09123456789',
        })
        self.assertContains(response, 'نامعتبر', status_code=200)

    def test_ad_create_expired_code(self):
        ac = AdAccessCode.objects.create(
            code="EXPIRED01", max_uses=3, uses_count=0,
            expires_at=timezone.now() - timedelta(days=1)
        )
        AdvertiserLedger.objects.create(
            first_name="تست", last_name="تست",
            access_code=ac,
            valid_from=timezone.now() - timedelta(days=10),
            expires_at=timezone.now() - timedelta(days=1),
            ads_limit=3, ads_count=0
        )
        response = self.client.post(reverse('shop:ad_create'), {
            'access_code': 'EXPIRED01',
            'category': self.ad_cat.id,
            'title': 'تست',
            'description': 'تست',
            'phone': '09123456789',
        })
        self.assertContains(response, 'منقضی', status_code=200)
