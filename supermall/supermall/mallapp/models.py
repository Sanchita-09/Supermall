from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# -------------------- Profile Model --------------------
class Profile(models.Model):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('merchant', 'Merchant'),
        ('admin', 'Admin'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_approved = models.BooleanField(default=False)
    contact = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

# -------------------- Shop Model --------------------
class Shop(models.Model):
    merchant = models.ForeignKey(User, on_delete=models.CASCADE)
    shop_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    contact = models.CharField(max_length=15)
    image = models.ImageField(upload_to='shop_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.shop_name

# -------------------- Product Model --------------------
class Product(models.Model):
    merchant = models.ForeignKey(User, on_delete=models.CASCADE)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# -------------------- Offer Model --------------------
class Offer(models.Model):
    merchant = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    discount = models.CharField(max_length=20)
    valid_till = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

# -------------------- Announcement Model --------------------
class Announcement(models.Model):
    TARGET_CHOICES = [
        ('user', 'Users'),
        ('merchant', 'Merchants'),
        ('both', 'Both'),
    ]

    title = models.CharField(max_length=200)
    message = models.TextField()
    target = models.CharField(max_length=10, choices=TARGET_CHOICES, default='both')
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# -------------------- Order Model --------------------
class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    date_ordered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"

# -------------------- Wishlist Model --------------------
class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

# -------------------- Auto Create / Update Profile --------------------
@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        if not hasattr(instance, 'profile'):
            role = getattr(instance, 'role', 'user')
            is_approved = True if role == 'merchant' else False
            Profile.objects.create(user=instance, role=role, is_approved=is_approved)
    else:
        try:
            instance.profile.save()
        except Profile.DoesNotExist:
            Profile.objects.create(user=instance, role='user')
