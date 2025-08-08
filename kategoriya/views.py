#kategoriya/views.py
from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from .models import category
from .serializers import CategorySerializer
from tovarlar.models import products
# Create your views here.

class CategoryListView(generics.ListAPIView):
    queryset = category.objects.filter(owner__isnull=True)
    serializer_class = CategorySerializer

def category_list_view(request):
    kategoriyalar = category.objects.filter(owner__isnull=True)
    return render(request, 'kategoriya/category_list.html', {'kategoriyalar': kategoriyalar})

def subcategory_list_view(request, pk):
    parent_kategoriya = get_object_or_404(category, pk=pk)
    subkategoriyalar = category.objects.filter(owner=parent_kategoriya)
    return render(request, 'kategoriya/subcategory_list.html', {
        'parent': parent_kategoriya,
        'subkategoriyalar': subkategoriyalar
    })

def subcategory_product_list_view(request, pk):
    subkategoriya = get_object_or_404(category, pk=pk)
    mahsulotlar = products.objects.filter(category=subkategoriya)
    return render(request, 'kategoriya/product_list_by_subcategory.html', {
        'subcategory': subkategoriya,
        'mahsulotlar': mahsulotlar
    })
