from django.db import models
from django.contrib.auth.models import User
# ==================================================
# USER ROLE / PROFILE TABLE
# (Admin / Customer / Delivery Person)
# ==================================================
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)   
    date_of_birth = models.DateField(blank=True, null=True) 
    # role = models.CharField(
    #     max_length=20,
    #     choices=[
    #         ('customer', 'Customer'),
    #         ('delivery', 'Delivery'),
    #     ],
    #     default='customer'
    # )

    def __str__(self):
        return self.user.username

# ==================================================
# CATEGORY TABLE
# ==================================================
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    # class Meta:
    #     db_table = 'category'

# ==================================================
# SUB-CATEGORY TABLE
# ==================================================
class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='subcategories/', blank=True, null=True)

    def __str__(self):
        return self.name
# ==================================================
# PRODUCT TABLE
# ==================================================
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
# ==================================================
# GALLERY TABLE
# ==================================================
class Gallery(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='gallery/')
# ==================================================
# CART TABLE
# ==================================================
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Cart - {self.user.username}"
# ==================================================
# CART ITEM TABLE
# ==================================================
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
# ==================================================
# ORDER TABLE
# ==================================================
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('paid', 'Paid'),
            ('assigned', 'Assigned'), 
            ('shipped', 'Shipped'),
            ('delivered', 'Delivered'),
            ('cancelled', 'Cancelled'),
        ],
        default='pending'
    )
    delivery_person = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='deliveries'
    )

    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    REFUND_STATUS = [
    ("none", "None"),
    ("requested", "Requested"),
    ("approved", "Approved"),
    ("rejected", "Rejected"),
]

    refund_status = models.CharField(max_length=20, choices=REFUND_STATUS, default="none")
    is_refunded = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id}"
# ==================================================
# wallet TABLE
# ==================================================
from django.contrib.auth.models import User

class Wallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="wallet")
    balance = models.FloatField(default=0)

    def __str__(self):
        return f"{self.user.username} Wallet"


class WalletTransaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.FloatField()
    type = models.CharField(max_length=10)  # Credit / Debit
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.type} - ₹{self.amount}"

# ==================================================
# ORDER ITEM TABLE
# ==================================================
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    # product = models.CharField(max_length=200)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)


# ==================================================
# PAYMENT TABLE
# ==================================================
class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=50)
    payment_status = models.CharField(max_length=20)
    transaction_id = models.CharField(max_length=100)
# ==================================================
# INVOICE TABLE
# ==================================================
class Invoice(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    invoice_number = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
# ==================================================
# FEEDBACK TABLE
# ==================================================
from django.contrib.auth.models import User

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=200)
    rating = models.IntegerField()
    message = models.TextField()
    reply = models.TextField(blank=True, null=True) 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.rating}"
# ==================================================
# REPORT TABLE (ADMIN USE)
# ==================================================
class Report(models.Model):
    report_type = models.CharField(max_length=100)
    generated_at = models.DateTimeField(auto_now_add=True)




from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

from django.contrib.auth.models import User
from django.db import models

class DeliveryPerson(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.user.username
