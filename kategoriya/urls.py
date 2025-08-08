#kategoriya/urls.py
from django.urls import path
from .views import CategoryListView
from . import views

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('kategoriyalar/', views.category_list_view, name='category-list'),
    path('kategoriyalar/<int:pk>/', views.subcategory_list_view, name='subcategory-list'),
    path('subkategoriya/<int:pk>/products/', views.subcategory_product_list_view, name='subcategory-products'),
]
