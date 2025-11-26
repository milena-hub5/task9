from django.contrib import admin
from django.utils.html import format_html
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'created_at', 'image_tag']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description']

    # мини-превью картинки
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height:50px; object-fit:cover;" />', obj.image)
        return "-"
    
    image_tag.short_description = 'Image Preview'
