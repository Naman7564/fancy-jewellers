from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Wishlist

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Info', {'fields': ('phone', 'address', 'city', 'state', 'pincode')}),
    )
    list_display = ('username', 'email', 'phone', 'is_staff')

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'created_at')
