from django.contrib import admin
from .models import BasketItem
# Register your models here.

@admin.register(BasketItem)
class BasketItemAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity', 'get_total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()
