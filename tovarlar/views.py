from django.db.models import Q
from django.shortcuts import render
from .models import products

def product_list_view(request):
    mahsulotlar = products.objects.all()
    return render(request, 'product_list.html', {'mahsulotlar': mahsulotlar})



def product_search_view(request):
    query = request.GET.get('q')
    mahsulotlar = products.objects.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(request, 'product_list.html', {'mahsulotlar': mahsulotlar})

def home(request):
    return render(request, 'base.html')
