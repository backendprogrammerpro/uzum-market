from django.contrib import admin
from .models import products, ProductImage
# Register your models here.
class ProductImageInline(admin.TabularInline):
    model = ProductImage

@admin.register(products)
class productsAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'shop', 'category')
    list_filter = ('shop', 'category')
    search_fields = ('name',)
    inlines = [ProductImageInline]

