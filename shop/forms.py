from django import forms
from .models import Order
from .provinces_data import PROVINCES_CITIES
from .validators import validate_iranian_national_id, validate_iranian_phone

PROVINCE_CHOICES = [('', '--- انتخاب استان ---')] + [(p, p) for p in PROVINCES_CITIES.keys()]

ALL_CITIES = set()
for cities in PROVINCES_CITIES.values():
    for c in cities:
        ALL_CITIES.add(c)
CITY_CHOICES = [('', '--- انتخاب شهرستان ---')] + [(c, c) for c in sorted(ALL_CITIES)]

class OrderCreateForm(forms.ModelForm):
    province = forms.ChoiceField(choices=PROVINCE_CHOICES, widget=forms.Select(attrs={'class': 'form-control', 'id': 'id_province'}))
    city = forms.ChoiceField(choices=CITY_CHOICES, widget=forms.Select(attrs={'class': 'form-control', 'id': 'id_city'}))
    phone = forms.CharField(max_length=11, validators=[validate_iranian_phone],
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'شماره تماس (۰۹...)', 'maxlength': '11'}))
    national_id = forms.CharField(max_length=10, validators=[validate_iranian_national_id],
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'کد ملی (۱۰ رقم)', 'maxlength': '10'}))

    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'province', 'city', 'address', 'postal_code', 'phone', 'national_id']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام خانوادگی'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'ایمیل (اختیاری)'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'آدرس'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'کد پستی'}),
        }
