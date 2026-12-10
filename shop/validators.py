import re
from django.core.exceptions import ValidationError

def validate_iranian_national_id(value):
    if not value:
        raise ValidationError('کد ملی الزامی است')
    if not value.isdigit() or len(value) != 10:
        raise ValidationError('کد ملی باید ۱۰ رقم باشد')
    if value == value[0] * 10:
        raise ValidationError('کد ملی نامعتبر است')
    check = int(value[9])
    s = sum(int(value[i]) * (10 - i) for i in range(9))
    r = s % 11
    if r < 2:
        valid = (check == r)
    else:
        valid = (check == 11 - r)
    if not valid:
        raise ValidationError('کد ملی نامعتبر است')

def validate_iranian_phone(value):
    if not value:
        raise ValidationError('شماره تماس الزامی است')
    if not re.match(r'^09\d{9}$', value):
        raise ValidationError('شماره تماس باید با ۰۹ شروع شده و ۱۱ رقم باشد')
