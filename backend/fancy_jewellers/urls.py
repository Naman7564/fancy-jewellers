from django.contrib import admin
from django.urls import path, include
from django.db.models import Sum
from django.conf import settings
from django.conf.urls.static import static
from users.views import profile_view

# Inject dashboard stats into default admin site
def custom_admin_index(self, request, extra_context=None):
    from products.models import Product
    from orders.models import Order
    from users.models import User
    from django.db.models import Sum
    
    extra_context = extra_context or {}
    extra_context['total_orders'] = Order.objects.count()
    extra_context['total_revenue'] = Order.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    extra_context['total_products'] = Product.objects.count()
    extra_context['total_users'] = User.objects.count()
    
    return admin.site.__class__.index(self, request, extra_context=extra_context)

hasattr(admin.site, 'index') # ensure it's loaded
# Bind the function as a method of the admin.site instance
admin.site.index = custom_admin_index.__get__(admin.site, admin.site.__class__)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products.urls')),
    path('cart/', include('cart.urls', namespace='cart')),
    path('wishlist/', include('users.urls', namespace='wishlist')),
    path('profile/', profile_view, name='profile'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
