from django.contrib import admin
from .models import category
# Register your models here.
@admin.register(category)
class categoryAdmin(admin.ModelAdmin):
    list_display = ('category_name', 'owner')
    list_filter = ('owner',)
    search_fields = ('category_name',)

