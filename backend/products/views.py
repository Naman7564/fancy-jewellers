from django.shortcuts import render
from .models import Product

def index(request):
    featured_products = Product.objects.filter(featured=True)[:4]
    return render(request, 'index.html', {'products': featured_products})

def catalog(request):
    products = Product.objects.all()
    
    # Filter by category if provided
    category = request.GET.get('category')
    if category:
        products = products.filter(category__slug=category)
    
    # Sort products
    sort = request.GET.get('sort')
    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    elif sort == 'newest':
        products = products.order_by('-id')
    
    return render(request, 'catalog.html', {'products': products})

def product_detail(request, slug):
    return render(request, 'product_detail.html')
