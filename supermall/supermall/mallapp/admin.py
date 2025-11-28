from django.contrib import admin
from .models import Profile, Shop, Product, Offer, Announcement, Order, Wishlist

# -------------------- Custom AdminSite --------------------
class MyAdminSite(admin.AdminSite):
    site_header = "SuperMall Admin"
    site_title = "SuperMall Dashboard"
    index_title = "Dashboard Overview"

admin_site = MyAdminSite(name='myadmin')

# -------------------- Profile Admin --------------------
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'is_approved', 'contact', 'address')
    list_filter = ('role', 'is_approved')
    search_fields = ('user__username', 'contact', 'address')
    ordering = ('role',)

# -------------------- Shop Admin --------------------
class ShopAdmin(admin.ModelAdmin):
    list_display = ('shop_name', 'merchant', 'category', 'location', 'created_at')
    list_filter = ('category',)
    search_fields = ('shop_name', 'merchant__username', 'category', 'location')
    ordering = ('shop_name',)

# -------------------- Product Admin --------------------
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'merchant', 'shop', 'price', 'stock', 'created_at')
    list_filter = ('merchant', 'shop')
    search_fields = ('name', 'merchant__username', 'shop__shop_name')
    ordering = ('name',)

# -------------------- Offer Admin --------------------
class OfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'merchant', 'discount', 'valid_till')
    list_filter = ('merchant', 'valid_till')
    search_fields = ('title', 'merchant__username')
    ordering = ('valid_till',)

# -------------------- Announcement Admin --------------------
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'target', 'date_posted')
    list_filter = ('target', 'date_posted')
    search_fields = ('title', 'message')
    ordering = ('-date_posted',)

# -------------------- Order Admin --------------------
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'shop', 'product', 'quantity', 'total_amount', 'status', 'date_ordered')
    list_filter = ('status', 'date_ordered')
    search_fields = ('user__username', 'shop__shop_name', 'product__name')
    ordering = ('-date_ordered',)

# -------------------- Wishlist Admin --------------------
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'added_at')
    search_fields = ('user__username', 'product__name')
    ordering = ('-added_at',)

# -------------------- Register models with custom admin --------------------
admin_site.register(Profile, ProfileAdmin)
admin_site.register(Shop, ShopAdmin)
admin_site.register(Product, ProductAdmin)
admin_site.register(Offer, OfferAdmin)
admin_site.register(Announcement, AnnouncementAdmin)
admin_site.register(Order, OrderAdmin)
admin_site.register(Wishlist, WishlistAdmin)
