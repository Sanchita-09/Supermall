from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Profile, Shop, Product, Offer, Announcement , Wishlist ,Order
from .forms import SignupForm
from django.http import HttpResponse, HttpResponseForbidden

# -------------------- HOME --------------------
def home(request):
    return render(request, 'home.html')


# -------------------- SIGNUP --------------------
def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            contact = form.cleaned_data['contact']
            address = form.cleaned_data['address']

            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
                return redirect('signup')

            user = User.objects.create_user(username=username, email=email, password=password)
            profile, created = Profile.objects.get_or_create(
                user=user,
                defaults={'role': role, 'contact': contact, 'address': address}
            )

            if not created:
                profile.role = role
                profile.contact = contact
                profile.address = address

            # Auto-approve for user and admin
            if role in ['user', 'admin']:
                profile.is_approved = True

            profile.save()
            messages.success(request, 'Signup successful! Please login.')
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'auth/signup.html', {'form': form})


# -------------------- LOGIN --------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            try:
                profile = user.profile  # Use existing profile
            except Profile.DoesNotExist:
                # Safety fallback
                profile = Profile.objects.create(user=user, role='user')

            # Check merchant approval
            if profile.role == 'merchant' and not profile.is_approved:
                messages.error(request, 'Your account is awaiting admin approval.')
                return redirect('login')

            # Log the user in
            login(request, user)

            # Redirect based on role
            if profile.role == 'admin':
                return redirect('admin_dashboard')
            elif profile.role == 'merchant':
                return redirect('merchant_dashboard')
            else:
                return redirect('user_dashboard')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'auth/login.html')


# -------------------- LOGOUT --------------------
def logout_view(request):
    logout(request)
    return redirect('home')


# -------------------- DASHBOARDS --------------------
@login_required
def user_dashboard(request):
    offers = Offer.objects.all().order_by('-id')[:5]
    shops = Shop.objects.all()[:5]

    # Show announcements meant for users or both
    announcements = Announcement.objects.filter(
        target__in=['user', 'both']
    ).order_by('-date_posted')[:3]

    return render(request, 'dashboards/user_dashboard.html', {
        'offers': offers,
        'shops': shops,
        'announcements': announcements
    })


@login_required
def merchant_dashboard(request):
    shops = Shop.objects.filter(merchant=request.user)

    # Show announcements meant for merchants or both
    announcements = Announcement.objects.filter(
        target__in=['merchant', 'both']
    ).order_by('-date_posted')[:3]

    return render(request, 'dashboards/merchant_dashboard.html', {
        'shops': shops,
        'announcements': announcements
    })


@login_required
def admin_dashboard(request):

    # Count stats
    total_merchants = Profile.objects.filter(role='merchant').count()
    total_users = Profile.objects.filter(role='user').count()
    total_shops = Shop.objects.count()

    # Recent activities (optional)
    recent_announcements = Announcement.objects.order_by('-date_posted')[:4]

    context = {
        "total_merchants": total_merchants,
        "total_users": total_users,
        "total_shops": total_shops,
        "recent_announcements": recent_announcements,
    }

    return render(request, "dashboards/admin_dashboard.html", context)

# -------------------- ADMIN MANAGEMENT --------------------
@login_required
def manage_merchants(request):
    merchants = Profile.objects.filter(role='merchant')
    return render(request, 'admin/manage_merchants.html', {'merchants': merchants})


@login_required
def view_merchant_details(request,merchant_id):
    merchant = get_object_or_404(Profile, id=merchant_id, role='merchant')

    # Fetch shops and offers belonging to this merchant
    shops = Shop.objects.filter(merchant=merchant.user)
    offers = Offer.objects.filter(merchant=merchant.user)

    return render(request, 'admin/view_merchant.html', {
        'merchant': merchant,
        'shops': shops,
        'offers': offers
    })

@login_required
def approve_merchant(request, merchant_id):
    merchant = get_object_or_404(Profile, id=merchant_id, role='merchant')
    merchant.is_approved = True
    merchant.save()
    messages.success(request, f"Merchant '{merchant.user.username}' approved successfully.")
    return redirect('manage_merchants')


@login_required
def reject_merchant(request, merchant_id):
    merchant = get_object_or_404(Profile, id=merchant_id, role='merchant')
    merchant.delete()
    messages.warning(request, f"Merchant '{merchant.user.username}' rejected and removed.")
    return redirect('manage_merchants')


@login_required
def delete_merchant(request, merchant_id):
    merchant = get_object_or_404(Profile, id=merchant_id, role='merchant')
    user = merchant.user
    merchant.delete()
    user.delete()
    messages.success(request, "Merchant deleted successfully.")
    return redirect('manage_merchants')


@login_required
def manage_users(request):
    users = Profile.objects.filter(role='user')
    return render(request, 'admin/manage_users.html', {'users': users})


@login_required
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        new_username = request.POST.get('username')
        new_email = request.POST.get('email')
        new_first = request.POST.get('first_name') or ""
        new_last = request.POST.get('last_name') or ""

        # 🔥 FIX: Prevent UNIQUE constraint error
        if new_username != user.username:
            if User.objects.filter(username=new_username).exists():
                messages.error(request, "Username already exists. Choose another.")
                return redirect('edit_user', user_id=user_id)
            user.username = new_username

        user.email = new_email
        user.first_name = new_first
        user.last_name = new_last

        user.save()
        messages.success(request, "User details updated successfully.")
        return redirect('manage_users')

    return render(request, 'admin/edit_user.html', {'user_obj': user})




@login_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.user == user:
        messages.error(request, "You cannot delete your own account.")
        return redirect('manage_users')
    user.delete()
    messages.success(request, "User deleted successfully.")
    return redirect('manage_users')


@login_required
def manage_shops(request):
    shops = Shop.objects.all()
    return render(request, 'admin/manage_shops.html', {'shops': shops})



@login_required
def manage_offers(request):
    offers = Offer.objects.all()
    return render(request, 'admin/manage_offers.html', {'offers': offers})


@login_required
def edit_shop(request, shop_id):
    shop = get_object_or_404(Shop, id=shop_id)
    return render(request, 'admin/edit_shop.html', {'shop': shop})


@login_required
def delete_shop(request, shop_id):
    shop = get_object_or_404(Shop, id=shop_id)
    shop.delete()
    messages.success(request, 'Shop deleted successfully.')
    return redirect('manage_shops')


@login_required
def edit_offer(request, offer_id):
    offer = get_object_or_404(Offer, id=offer_id)
    return render(request, 'admin/edit_offer.html', {'offer': offer})


@login_required
def delete_offer(request, offer_id):
    offer = get_object_or_404(Offer, id=offer_id)
    offer.delete()
    messages.success(request, 'Offer deleted successfully.')
    return redirect('manage_offers')

# -------------------- SUPERADMIN ANNOUNCEMENT MANAGEMENT --------------------
@login_required
def manage_announcements(request):
    announcements = Announcement.objects.all().order_by('-date_posted')
    return render(request, 'admin/manage_announcements.html', {'announcements': announcements})


@login_required
def add_announcement(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        target = request.POST.get("target")

        Announcement.objects.create(title=title, message=message, target=target)
        messages.success(request, "Announcement posted successfully!")
        return redirect('manage_announcements')

    return render(request, 'admin/add_announcement.html')

@login_required
def edit_announcement(request, announcement_id):
    announcement = get_object_or_404(Announcement, id=announcement_id)

    if request.method == 'POST':
        announcement.title = request.POST.get('title')
        announcement.message = request.POST.get('message')
        announcement.target = request.POST.get("target") 
        
        announcement.save()
        messages.success(request, "Announcement updated successfully.")
        return redirect('manage_announcements')

    return render(request, 'admin/edit_announcement.html', {'announcement': announcement})


@login_required
def delete_announcement(request, announcement_id):
    announcement = get_object_or_404(Announcement, id=announcement_id)

    # Only admin can delete announcements
    if request.user.profile.role != 'admin':
        messages.error(request, "You are not authorized to delete announcements.")
        return redirect('home')

    announcement.delete()
    messages.success(request, "Announcement deleted successfully.")
    return redirect('manage_announcements')



# -------------------- MERCHANT PAGES --------------------
@login_required
def add_shop(request):
    if request.method == 'POST':
        shop_name = request.POST['shop_name']
        category = request.POST['category']
        location = request.POST['location']
        description = request.POST['description']
        contact = request.POST['contact']
        image = request.FILES.get('image')

        Shop.objects.create(
            merchant=request.user,
            shop_name=shop_name,
            category=category,
            location=location,
            description=description,
            contact=contact,
            image=image
        )
        messages.success(request, 'Shop added successfully.')
        return redirect('merchant_dashboard')
    return render(request, 'merchant/add_shop.html')


@login_required
def manage_products(request):
    products = Product.objects.filter(merchant=request.user)
    return render(request, 'merchant/manage_products.html', {'products': products})





@login_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'merchant/edit_product.html', {'product': product})


@login_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    messages.success(request, 'Product deleted successfully.')
    return redirect('manage_products')


@login_required
def merchant_manage_offers(request):
    offers = Offer.objects.filter(merchant=request.user)
    return render(request, 'merchant/manage_offers.html', {'offers': offers})


@login_required
def add_offer(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        discount = request.POST.get('discount')
        valid_till = request.POST.get('valid_till')
        description = request.POST.get('description')

        Offer.objects.create(
            merchant=request.user,
            title=title,
            discount=discount,
            valid_till=valid_till,
            description=description
        )
        messages.success(request, "Offer added successfully!")
        return redirect('merchant_manage_offers')

    return render(request, 'merchant/add_offer.html')


@login_required
def merchant_delete_offer(request, offer_id):
    offer = get_object_or_404(Offer, id=offer_id)
    offer.delete()
    messages.success(request, 'Offer deleted successfully.')
    return redirect('merchant_manage_offers')


@login_required
def view_orders(request):
    merchant = request.user  # logged-in merchant
    orders = Order.objects.filter(shop__merchant=merchant)
    return render(request, 'merchant/view_orders.html', {"orders": orders})


@login_required
def merchant_profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'merchant/merchant_profile.html', {'profile': profile})


@login_required
def merchant_announcements(request):
    announcements = Announcement.objects.filter(target__in=['merchant', 'both']).order_by('-date_posted')
    return render(request, 'merchant/merchant_announcements.html', {'announcements': announcements})


# -------------------- USER PAGES --------------------
@login_required
def view_shops(request):
    shops = Shop.objects.all()
    return render(request, 'users/view_shops.html', {'shops': shops})

@login_required
def view_products(request, shop_id):
    shop = get_object_or_404(Shop, id=shop_id)
    products = Product.objects.filter(shop=shop)

    context = {
        'shop': shop,
        'products': products
    }
    return render(request, 'users/view_products.html', context)


@login_required
def view_offers(request):
    offers = Offer.objects.all().order_by('-id')
    return render(request, 'users/view_offers.html', {'offers': offers})


@login_required
def place_order(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        quantity = int(request.POST.get("quantity"))
        total = product.price * quantity

        # Create order
        Order.objects.create(
            user=request.user,
            shop=product.shop,
            product=product,
            quantity=quantity,
            total_amount=total,
            status="Successfull"   # <---- IF YOU WANT SUCCESS AFTER PAYMENT
        )

        return redirect("order_history")

    return render(request, "users/place_order.html", {"product": product})

@login_required
def mark_delivered(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Only the merchant who owns the shop can update the order
    if order.shop.merchant != request.user:
        return HttpResponseForbidden("You are not allowed to update this order.")

    order.status = "Delivered"
    order.save()
    return redirect('view_orders')

@login_required
def add_product(request):
    # Give merchant a choice of their shops
    merchant_shops = Shop.objects.filter(merchant=request.user)

    # If merchant has no shops, redirect them to create one
    if not merchant_shops.exists():
        messages.warning(request, "You need to create a shop before adding products.")
        return redirect('add_shop')

    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price') or 0
        stock = request.POST.get('stock') or 0
        description = request.POST.get('description')
        image = request.FILES.get('image')
        shop_id = request.POST.get('shop_id')

        # Validate selected shop belongs to this merchant
        try:
            shop = Shop.objects.get(id=shop_id, merchant=request.user)
        except Shop.DoesNotExist:
            messages.error(request, "Invalid shop selected.")
            return redirect('add_product')

        Product.objects.create(
            merchant=request.user,
            shop=shop,
            name=name,
            price=price,
            stock=stock,
            description=description,
            image=image
        )
        messages.success(request, "Product added successfully!")
        return redirect('manage_products')

    return render(request, 'merchant/add_product.html', {'shops': merchant_shops})


@login_required
def order_history(request):
    user_orders = Order.objects.filter(user=request.user).select_related('product').order_by('-date_ordered')
    return render(request, 'users/order_history.html', {'orders': user_orders})


@login_required
def user_announcements(request):
    announcements = Announcement.objects.filter(target__in=['user', 'both']).order_by('-date_posted')
    return render(request, 'users/user_announcements.html', {'announcements': announcements})


@login_required
def user_profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        profile.contact = request.POST.get('contact')
        profile.address = request.POST.get('address')
        profile.save()
        messages.success(request, "Profile updated successfully.")
        return redirect('user_profile')
    return render(request, 'users/user_profile.html', {'profile': profile})


@login_required
def wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user)
    return render(request, 'users/wishlist.html', {'wishlist_items': wishlist_items})


@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)

    if created:
        messages.success(request, f"‘{product.name}’ added to your wishlist.")
    else:
        messages.info(request, f"‘{product.name}’ is already in your wishlist.")

    return redirect('view_products', shop_id=product.shop.id)

@login_required
def remove_from_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Wishlist.objects.filter(user=request.user, product=product).delete()
    messages.success(request, f"‘{product.name}’ removed from your wishlist.")
    return redirect('wishlist')
