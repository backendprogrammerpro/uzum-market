from django.contrib import admin
from .models import Shop
# Register your models here.



@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)