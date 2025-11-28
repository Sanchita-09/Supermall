from django.urls import path
from . import views

urlpatterns = [

    # --------------- AUTHORIZATION (Everyone) ---------------------
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ------------------- DASHBOARDS ------------------------
    path('user/dashboard/', views.user_dashboard, name='user_dashboard'),
    path('merchant/dashboard/', views.merchant_dashboard, name='merchant_dashboard'),
    path('superadmin/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # ----------- SUPERADMIN: MERCHANT MANAGEMENT ----------
    path('superadmin/manage_merchants/', views.manage_merchants, name='manage_merchants'),
    path('superadmin/view_merchant/<int:merchant_id>/', views.view_merchant_details, name='view_merchant_details'),
    path('superadmin/approve_merchant/<int:merchant_id>/', views.approve_merchant, name='approve_merchant'),
    path('superadmin/reject_merchant/<int:merchant_id>/', views.reject_merchant, name='reject_merchant'),
    path('superadmin/delete_merchant/<int:merchant_id>/', views.delete_merchant, name='delete_merchant'),

    # ------------- SUPERADMIN: USER MANAGEMENT -------------
    path('superadmin/manage_users/', views.manage_users, name='manage_users'),
    path('superadmin/edit_user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('superadmin/delete_user/<int:user_id>/', views.delete_user, name='delete_user'),

    # ------------- SUPERADMIN: SHOP MANAGEMENT -------------
    path('superadmin/manage_shops/', views.manage_shops, name='manage_shops'),
    path('superadmin/edit_shop/<int:shop_id>/', views.edit_shop, name='edit_shop'),
    path('superadmin/delete_shop/<int:shop_id>/', views.delete_shop, name='delete_shop'),

    # ------------ SUPERADMIN: OFFER MANAGEMENT -------------
    path('superadmin/manage_offers/', views.manage_offers, name='manage_offers'),
    path('superadmin/edit_offer/<int:offer_id>/', views.edit_offer, name='edit_offer'),
    path('superadmin/delete_offer/<int:offer_id>/', views.delete_offer, name='delete_offer'),

    # -------- SUPERADMIN: ANNOUNCEMENT MANAGEMENT ----------
    path('superadmin/manage_announcements/', views.manage_announcements, name='manage_announcements'),
    path('superadmin/add_announcement/', views.add_announcement, name='add_announcement'),
    path('superadmin/edit_announcement/<int:announcement_id>/', views.edit_announcement, name='edit_announcement'),
    path('superadmin/delete_announcement/<int:announcement_id>/', views.delete_announcement, name='delete_announcement'),

    # ------------------- MERCHANT PAGES --------------------
    path('merchant/add_shop/', views.add_shop, name='add_shop'),

    # -------------------Product Management ----------------------
    path('merchant/manage_products/', views.manage_products, name='manage_products'),
    path('merchant/add_product/', views.add_product, name='add_product'),
    path('merchant/edit_product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('merchant/delete_product/<int:product_id>/', views.delete_product, name='delete_product'),

    # -------------------Merchant Offers ----------------------
    path('merchant/manage_offers/', views.merchant_manage_offers, name='merchant_manage_offers'),
    path('merchant/add_offer/', views.add_offer, name='add_offer'),
    path('merchant/delete_offer/<int:offer_id>/', views.merchant_delete_offer, name='merchant_delete_offer'),

    # -------------------Orders ----------------------
    path('merchant/view_orders/', views.view_orders, name='view_orders'),
    path('merchant/order/<int:order_id>/delivered/', views.mark_delivered, name='mark_delivered'),

    # --------------------- Merchant Profile & Announcements ----------------------
    path('merchant/profile/', views.merchant_profile, name='merchant_profile'),
    path('merchant/announcements/', views.merchant_announcements, name='merchant_announcements'),

    # --------------------- USER PAGES ----------------------
    path('user/view_shops/', views.view_shops, name='view_shops'),
    path('user/view_offers/', views.view_offers, name='view_offers'),
    path('user/view_products/<int:shop_id>/', views.view_products, name='view_products'),
    path('user/place_order/<int:product_id>/', views.place_order, name='place_order'),
    path('user/order_history/', views.order_history, name='order_history'),
    path('user/announcements/', views.user_announcements, name='user_announcements'),
    path('user/profile/', views.user_profile, name='user_profile'),
    path('user/wishlist/', views.wishlist, name='wishlist'),

    # -------------------Wishlist Actions ------------------------------
    path('user/add_to_wishlist/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('user/remove_from_wishlist/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
]
