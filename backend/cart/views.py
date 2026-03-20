from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Cart, CartItem
from products.models import Product


def get_or_create_cart(request):
    """Get or create a cart for the current user/session."""
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(
            user=request.user,
            defaults={'session_key': None}
        )
    else:
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        cart, created = Cart.objects.get_or_create(
            session_key=session_key,
            user=None
        )
    return cart


def cart_detail(request):
    """Display the cart contents."""
    cart = get_or_create_cart(request)
    return render(request, 'cart.html', {'cart': cart})


@require_POST
def cart_add(request, product_id):
    """Add a product to the cart."""
    cart = get_or_create_cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': quantity}
    )

    if not created:
        cart_item.quantity += quantity
        cart_item.save()

    messages.success(request, f'{product.name} added to your cart!')

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'total_items': cart.total_items,
            'message': f'{product.name} added to your cart!'
        })

    return redirect('cart:cart_detail')


@require_POST
def cart_remove(request, product_id):
    """Remove a product from the cart."""
    cart = get_or_create_cart(request)
    product = get_object_or_404(Product, id=product_id)

    try:
        cart_item = CartItem.objects.get(cart=cart, product=product)
        cart_item.delete()
        messages.success(request, f'{product.name} removed from your cart.')
    except CartItem.DoesNotExist:
        messages.error(request, 'Item not found in cart.')

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'total_items': cart.total_items
        })

    return redirect('cart:cart_detail')


@require_POST
def cart_update(request, product_id):
    """Update the quantity of a product in the cart."""
    cart = get_or_create_cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))

    try:
        cart_item = CartItem.objects.get(cart=cart, product=product)

        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, f'Updated {product.name} quantity.')
        else:
            cart_item.delete()
            messages.success(request, f'{product.name} removed from your cart.')

    except CartItem.DoesNotExist:
        messages.error(request, 'Item not found in cart.')

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'total_items': cart.total_items,
            'subtotal': float(cart_item.subtotal) if quantity > 0 else 0,
            'total': float(cart.total)
        })

    return redirect('cart:cart_detail')
