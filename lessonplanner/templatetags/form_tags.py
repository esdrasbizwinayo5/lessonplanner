from django import template

from django.contrib.humanize.templatetags.humanize import intcomma

register = template.Library()

@register.filter(name='add_class')
def add_class(field, css):
    try:
        return field.as_widget(attrs={'class': css})
    except AttributeError:
        return field  # safely fallback if it's not a BoundField

@register.filter
def comma_format(value):
    """
    A custom template filter to format numbers with commas.
    """
    try:
        # Ensure the value is cast to a float or int for formatting
        value = float(value)
        return intcomma(value)
    except (ValueError, TypeError):
        # If value is not a number, return it as is
        return value



