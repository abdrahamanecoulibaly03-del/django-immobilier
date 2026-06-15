from django import template
from ..models import Category, Tag

register = template.Library()

@register.inclusion_tag('biens/list_categories.html')
def show_categories(cat_selected_id=0):
    cats = Category.objects.all()
    return {'cats': cats, 'cat_selected': cat_selected_id}

@register.simple_tag
def show_all_tags():
    return Tag.objects.all()