from django.shortcuts import render
from .models import Product

def index(request):
    featured_products = Product.objects.filter(featured=True)[:4]
    return render(request, 'index.html', {'products': featured_products})

def catalog(request):
    return render(request, 'catalog.html')

def product_detail(request, slug):
    return render(request, 'product_detail.html')
