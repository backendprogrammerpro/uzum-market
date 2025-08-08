from django.urls import path
from .views import product_list_view, product_search_view
from .views import home
urlpatterns = [
    path('', product_list_view, name='product-list'),
    path('search/', product_search_view, name='product-search'),
    path('', home, name='home'),
]
