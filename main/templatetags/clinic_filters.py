from django import template
register = template.Library()

@register.filter(name='years_ru')
def years_ru(value):
    try:
        num = int(value)
    except (ValueError, TypeError):
        return value

    if 11 <= num % 100 <= 19:
        word = 'лет'
    elif num % 10 == 1:
        word = 'год'
    elif 2 <= num % 10 <= 4:
        word = 'года'
    else:
        word = 'лет'

    return f"{num } {word}"


@register.filter
def format_salary(value):
    return f"{value:,} €".replace(",", " ")
