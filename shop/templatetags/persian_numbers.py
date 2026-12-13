from django import template
register = template.Library()

yekan = ['', 'یک', 'دو', 'سه', 'چهار', 'پنج', 'شش', 'هفت', 'هشت', 'نه']
dahgan = ['', '', 'بیست', 'سی', 'چهل', 'پنجاه', 'شصت', 'هفتاد', 'هشتاد', 'نود']
dahyek = ['ده', 'یازده', 'دوازده', 'سیزده', 'چهارده', 'پانزده', 'شانزده', 'هفده', 'هجده', 'نوزده']
sadgan = ['', 'صد', 'دویست', 'سیصد', 'چهارصد', 'پانصد', 'ششصد', 'هفتصد', 'هشتصد', 'نهصد']
steps = ['', ' هزار', ' میلیون', ' میلیارد', ' تریلیون']

def _convert_three_digit(num):
    if num == 0: return ''
    parts = []
    sad = num // 100
    if sad > 0: parts.append(sadgan[sad])
    baghimande = num % 100
    if 10 <= baghimande < 20:
        parts.append(dahyek[baghimande - 10])
    else:
        dah = baghimande // 10
        if dah > 0: parts.append(dahgan[dah])
        yek = baghimande % 10
        if yek > 0: parts.append(yekan[yek])
    return ' و '.join(parts)

@register.filter(name='to_persian_words')
def to_persian_words(value):
    try:
        num = int(float(value))
    except:
        return value
    
    if num == 0: return 'صفر'
    
    parts = []
    step = 0
    while num > 0:
        three_digit = num % 1000
        if three_digit > 0:
            text = _convert_three_digit(three_digit)
            if text:
                parts.insert(0, text + steps[step])
        num //= 1000
        step += 1
    return ' و '.join(parts)


@register.filter(name='price_dots')
def price_dots(value):
    try:
        num = int(float(value))
        formatted = f"{num:,}".replace(",", ".")
        persian = '۰۱۲۳۴۵۶۷۸۹'
        english = '0123456789'
        trans = str.maketrans(english, persian)
        return formatted.translate(trans)
    except:
        return value
