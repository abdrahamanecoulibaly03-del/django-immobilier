from django.contrib import admin
from .models import Bien, Category, Tag

class BienAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'is_published')
    list_display_links = ('id', 'title')

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')

class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')

admin.site.register(Bien, BienAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Tag, TagAdmin)