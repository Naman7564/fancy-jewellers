from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Wishlist
from products.models import Product


@login_required
def profile_view(request):
    """Display the user's profile."""
    return render(request, 'profile.html', {'user': request.user})


@login_required
def wishlist_detail(request):
    """Display the user's wishlist."""
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('product', 'product__category').prefetch_related('product__images')
    return render(request, 'wishlist.html', {'wishlist_items': wishlist_items})


@login_required
@require_POST
def wishlist_add(request, product_id):
    """Add a product to the wishlist."""
    product = get_object_or_404(Product, id=product_id)
    
    wishlist_item, created = Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )
    
    if created:
        message = f'{product.name} added to your wishlist!'
    else:
        message = f'{product.name} is already in your wishlist.'
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'in_wishlist': True,
            'message': message
        })
    
    messages.success(request, message)
    return redirect('wishlist:wishlist_detail')


@login_required
@require_POST
def wishlist_remove(request, product_id):
    """Remove a product from the wishlist."""
    product = get_object_or_404(Product, id=product_id)
    
    try:
        wishlist_item = Wishlist.objects.get(user=request.user, product=product)
        wishlist_item.delete()
        message = f'{product.name} removed from your wishlist.'
    except Wishlist.DoesNotExist:
        message = 'Item not found in wishlist.'
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'in_wishlist': False,
            'message': message
        })
    
    messages.success(request, message)
    return redirect('wishlist:wishlist_detail')
