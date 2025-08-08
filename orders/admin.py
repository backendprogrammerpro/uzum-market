from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ['product', 'quantity', 'get_total_price']
    readonly_fields = ['get_total_price']
    show_change_link = False

    def get_total_price(self, obj):
        return obj.get_total_price()
    get_total_price.short_description = "Umumiy narx"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_price', 'total_item', 'created_at']
    readonly_fields = ['total_price', 'total_item', 'created_at', 'updated_at']
    inlines = [OrderItemInline]
    search_fields = ['user__username']
    list_filter = ['created_at']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'quantity', 'get_total_price']
    readonly_fields = ['get_total_price']
    search_fields = ['product__name', 'order__user__username']
    list_filter = ['product']
    ordering = ['-order']





