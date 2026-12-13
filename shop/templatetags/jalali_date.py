import jdatetime
from django import template
register = template.Library()

@register.filter(name='to_jalali')
def to_jalali(value, fmt='%Y/%m/%d'):
    if not value: return value
    return jdatetime.date.fromgregorian(date=value).strftime(fmt)
