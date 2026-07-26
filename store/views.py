
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

from .models import Product, SubCategory, Feedback
import razorpay, json
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import logout
from django.shortcuts import redirect
import openpyxl
from openpyxl import Workbook
from django.http import HttpResponse


def index(request):
    return render(request, "store/home.html")

def home(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')[:4]
    return render(request, 'store/home.html', {
        'feedbacks': feedbacks
    })

def category_products(request, id):
    # get products by category
    products = Product.objects.filter(category_id=id)
    return render(request, "store/category_products.html", {"products": products})

def flowers(request):
    return render(request, 'store/flowers.html')
def bouquets(request):
    return render(request, 'store/bouquets.html')


def occasions(request):
    return render(request, 'store/occasions.html')

def plants(request):
    return render(request,'store/plants2.html')

def knowflower(request):
    return render(request,'store/knowflower.html')

def customer_care(request):
    return render(request, 'store/customer_care.html')

def faq(request):
    return render(request, 'store/faq.html')

def shipping(request):
    return render(request, 'store/shipping.html')

def returns(request):
    return render(request, 'store/returns.html')

def freshflowers(request):
    return render(request, 'store/freshflowers.html')
def wedding(request):
    return render(request, 'store/wedding.html')
def anniversary(request):
    return render(request, 'store/Anniversary.html')
def sympathy(request):
    return render(request, 'store/sympathy.html')
def indoorplants(request):
    return render(request, 'store/indoorplants.html')
def outdoorplants(request):
    return render(request, 'store/outdoorplants.html')
def equipment(request):
    return render(request, 'store/equipment.html')
from django.contrib.auth.decorators import login_required
@login_required(login_url="login")
def cart_view(request):
    return render(request,'store/cart.html')
def reviews(request):
    return render(request, 'store/reviews.html')
def success(request):
    return render(request, 'store/success.html')
def freshflowers(request):
    subcategory = get_object_or_404(SubCategory, name='Fresh Flowers')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/freshflowers.html', {
        'subcategory': subcategory,
        'products': products
    })
def bouquets(request):
    subcategory = get_object_or_404(SubCategory, name='Bouquets')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/bouquets.html', {
        'subcategory': subcategory,
        'products': products
    })
    
def indoorplants(request):
    subcategory = get_object_or_404(SubCategory, name='Indoorplants')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/indoorplants.html', {
        'subcategory': subcategory,
        'products': products
    })
def outdoorplants(request):
    subcategory = get_object_or_404(SubCategory, name='Outdoorplants')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/outdoorplants.html', {
        'subcategory': subcategory,
        'products': products
    })
def equipment(request):
    subcategory = get_object_or_404(SubCategory, name='Equipment')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/equipment.html', {
        'subcategory': subcategory,
        'products': products
    })

def wedding(request):
    subcategory = get_object_or_404(SubCategory, name='Wedding')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/wedding.html', {
        'subcategory': subcategory,
        'products': products
    })

def birthday(request):
    subcategory = get_object_or_404(SubCategory, name__iexact='birthdays')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/birthday.html', {
        'subcategory': subcategory,
        'products': products
    })

def anniversary(request):
    subcategory = get_object_or_404(SubCategory, name__iexact='Anniversary')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/Anniversary.html', {
        'subcategory': subcategory,
        'products': products
    })
def sympathy(request):
    subcategory = get_object_or_404(SubCategory, name__iexact='sympathy')
    products = Product.objects.filter(subcategory=subcategory)

    return render(request, 'store/sympathy.html', {
        'subcategory': subcategory,
        'products': products
    })


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['product_name', 'rating', 'message']
        widgets = {
            'product_name': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Enter product name'
            }),
            'rating': forms.NumberInput(attrs={
                'required': True,
                'min': 1,
                'max': 5
            }),
            'message': forms.Textarea(attrs={
                'required': True,
                'placeholder': 'Write your feedback'
            }),
        }

@login_required
def add_feedback(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)  # ⬅️ stop auto save
            feedback.user = request.user        # ⬅️ SET USER
            feedback.save()
            return redirect("home")  # or home
    else:
        form = FeedbackForm()

    return render(request, "store/add_feedback.html", {"form": form})




# from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
@login_required(login_url="login")
# @staff_member_required
def view_feedback(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    return render(
        request,
        "store/admin_panel/feedback_view.html",
        {"feedback": feedback}
    )

@login_required(login_url="login")
# @staff_member_required
def delete_feedback(request, pk):
    feedback = get_object_or_404(Feedback, pk=pk)
    feedback.delete()
    return redirect("admin_feedback")



def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'store/feedbacks.html', {'feedbacks': feedbacks})



from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔹 CLEAR OLD BROWSER CART
            request.session["clear_cart"] = True

            # 🔹 LOAD USER CART FROM DB
            from .models import Cart, CartItem

            cart_obj, created = Cart.objects.get_or_create(user=user)
            items = CartItem.objects.filter(cart=cart_obj)

            cart_data = []
            for item in items:
                cart_data.append({
                    "name": item.product.name,
                    "price": float(item.product.price),
                    "image": item.product.image.url if item.product.image else "",
                    "quantity": item.quantity
                })

            request.session["db_cart"] = cart_data

            return redirect("home")

        else:
            return render(request, "store/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "store/login.html")


from django.contrib.auth.models import User
from django.contrib.auth import login
from django.shortcuts import redirect, render

def signup_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")
        address = request.POST.get("address")
        dob = request.POST.get("dob")

        if password != confirm:
            return render(request, "store/signup.html", {
                "error": "Passwords do not match"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "store/signup.html", {
                "error": "Username already exists"
            })

        # ✅ Create User
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # ✅ Profile already created by signal
        user.profile.phone = phone
        user.profile.address = address
        user.profile.date_of_birth = dob
        user.profile.save()

        # login(request, user)
        # return redirect("home")
        return redirect("login")

    return render(request, "store/signup.html")

def logout_view(request):
    logout(request)
    return redirect("login")

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Order, OrderItem

from .models import Product
from .models import Profile

@login_required(login_url="login")
def checkout(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, "store/checkout.html", {
        "profile": profile
    })

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order
from .models import Product 

import json

# ///==================main======================////
@csrf_exempt
@login_required
def place_order(request):
    if request.method != "POST":
        return JsonResponse({"success": False, "error": "Not POST"})

    data = json.loads(request.body)
    cart = data.get("cart")

    if not cart:
        return JsonResponse({"success": False, "error": "Cart empty"})

    total = 0
    for item in cart:
        total += float(item["price"]) * int(item["quantity"])

    order = Order.objects.create(
        user=request.user,
        total_amount=total,
        address=data.get("address")
    )

    from .models import Product

    for item in cart:
        product = Product.objects.filter(name=item["name"]).first()
        # product = Product.objects.get(name=item["name"])
   # 🔥 important

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=int(item["quantity"]),
            price=float(item["price"])
        )

    request.session["order_total"] = total
    request.session["order_id"] = order.id
    request.session.modified = True

    return JsonResponse({
        "success": True,
        "redirect_url": "/success/"
    })


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    # ✅ Show popup if refund approved
    for order in orders:
        if order.refund_status == "Approved" and not order.is_refunded:
            messages.success(request, f"₹{order.total_amount} refunded to wallet!")

    return render(request, "store/my_orders.html", {"orders": orders})
@login_required(login_url="login")
# @staff_member_required
def reply_feedback(request, id):
    feedback = get_object_or_404(Feedback, id=id)

    if request.method == "POST":
        feedback.reply = request.POST.get("reply")   # ✅ correct field
        feedback.save()
        return redirect("admin_feedback")

    return render(request, "store/admin_panel/reply_feedback.html", {"feedback": feedback})


# //============main==============//
@login_required
def delivery_dashboard(request):

    # ✅ prevent crash
    if not hasattr(request.user, "profile"):
        return redirect("home")

   

    # orders assigned to this delivery person
    orders = Order.objects.filter(delivery_person=request.user)

    # ✅ notification count (assigned orders)
    assigned_count = orders.filter(status="assigned").count()

    # ✅ earnings
    delivered_orders = orders.filter(status="delivered").count()
    earning_per_order = 50   # you can change
    total_earnings = delivered_orders * earning_per_order

    return render(request, "delivery/dashboard.html", {
        "orders": orders,
        "assigned_count": assigned_count,
        "delivered_orders": delivered_orders,
        "total_earnings": total_earnings,
        "earning_per_order": earning_per_order,
    })

@login_required
def update_status(request, id):
    order = Order.objects.get(id=id)
    order.status = "delivered"
    order.save()
    return redirect("delivery_dashboard")


@login_required
def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # Prevent multiple requests
    if order.refund_status != "none":
        messages.error(request, "Cancel request already submitted.")
        return redirect('my_orders')

    # Allow cancel
    if order.status in ['pending', 'paid', 'delivered']:
        order.refund_status = "requested"
        order.save()

        messages.success(request, "Cancel request sent to admin.")
    else:
        messages.error(request, "This order cannot be cancelled.")

    return redirect('my_orders')

# store/views.py (or your app name)
from django.contrib.auth.decorators import login_required
# from django.contrib.admin.views.decorators import staff_member_required
@login_required(login_url="login")
# @staff_member_required
def refund_requests(request):
    orders = Order.objects.exclude(refund_status="none")  # show all except none

    return render(request, "store/admin_panel/refund_requests.html", {
        "orders": orders
    })
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import get_object_or_404, redirect
from .models import Order, Wallet, WalletTransaction

from .models import Wallet, WalletTransaction

from django.contrib import messages  # ✅ ADD THIS at top
from django.contrib.auth.decorators import login_required
@login_required(login_url="login")
# @staff_member_required
def handle_refund(request, order_id, action):
    order = get_object_or_404(Order, id=order_id)

    if order.refund_status != "requested":
        return redirect("refund_requests")

    if action == "approve":
        wallet, created = Wallet.objects.get_or_create(user=order.user)

        wallet.balance += float(order.total_amount)
        wallet.save()

        WalletTransaction.objects.create(
            user=order.user,
            amount=order.total_amount,
            type="Credit",
            description=f"Refund for Order #{order.id}"
        )

        order.refund_status = "approved"
        order.is_refunded = True
        order.status = "cancelled"
        order.save()

        # ✅ ADD MESSAGE HERE
        messages.success(
            request,
            f"₹{order.total_amount} refunded to wallet successfully!"
        )

    elif action == "reject":
        order.refund_status = "rejected"
        order.save()

        messages.error(request, "Refund request rejected.")

    return redirect("refund_requests")
@login_required
def wallet_view(request):
    wallet, created = Wallet.objects.get_or_create(user=request.user)
    transactions = WalletTransaction.objects.filter(user=request.user).order_by('-id')

    return render(request, "store/wallet.html", {
        "wallet": wallet,
        "transactions": transactions
    })

@login_required
def success(request):
    total = request.session.get("order_total")
    order_id = request.session.get("order_id")

    if not total:
        return redirect("cart")

    request.session.pop("order_total", None)
    request.session.pop("order_id", None)

    return render(request, "store/success.html", {
        "total": total,
        "order_id": order_id
    })


from django.contrib.auth.decorators import login_required
# from django.contrib.admin.views.decorators import staff_member_required
from .models import Category,Product,Order,Feedback
@login_required(login_url="login")
# @staff_member_required
def admin_categories(request):
    categories = Category.objects.all()
    return render(
        request,
        "store/admin_panel/categories.html",
        {"categories": categories}
    )


@login_required(login_url="login")
# @staff_member_required
def admin_users(request):
    users = User.objects.filter(is_staff=False, is_superuser=False)

    return render(request, "store/admin_panel/users.html", {
        "users": users
    })

from .models import Profile


def admin_user_view(request, pk):
    user = get_object_or_404(User, pk=pk)

    return render(request, "store/admin_panel/user_view.html", {
        "user": user
    })


def admin_user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect("admin_users")


from .models import DeliveryPerson, Order

@login_required(login_url="login")
def admin_orders(request):

    orders = Order.objects.all().order_by('-created_at')

    # Get all delivery persons
    delivery_persons = DeliveryPerson.objects.all()


    return render(request, "store/admin_panel/orders.html", {
        "orders": orders,
        "delivery_persons": delivery_persons
    })

def assign_delivery(request, order_id):

    if request.method == "POST":
        order = get_object_or_404(Order, id=order_id)
        delivery_id = request.POST.get("delivery_person")

        if delivery_id:
            order.delivery_person = User.objects.get(id=delivery_id)
            order.status = "assigned"
            order.save()

    return redirect("admin_orders")

@login_required
def mark_out_for_delivery(request, id):
    order = get_object_or_404(Order, id=id, delivery_person=request.user)
    order.status = "out_for_delivery"
    order.save()
    return redirect("delivery_dashboard")




from django.shortcuts import render
from .models import Order

def track_order(request):

    order = None
    error = None

    if request.method == "POST":
        order_id = request.POST.get("order_id")

        try:
            order = Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            error = "Order not found"

    return render(request, "store/track_order.html", {
        "order": order,
        "error": error
    })
@login_required(login_url="login")
# @staff_member_required
def admin_feedback(request):
    feedbacks = Feedback.objects.all().order_by("-id")
    return render(
        request,
        "store/admin_panel/feedback.html",
        {"feedbacks": feedbacks}
    )


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
# from django.contrib.admin.views.decorators import staff_member_required
from .models import Category,SubCategory
@login_required(login_url="login")
# @staff_member_required
def add_category(request):
    if request.method == "POST":
        name = request.POST.get("name")

        if name:
            Category.objects.create(name=name)
            return redirect("admin_categories")

    return render(request, "store/admin_panel/add_category.html")
@login_required(login_url="login")
# @staff_member_required
def edit_category(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        name = request.POST.get("name")

        if name:
            category.name = name
            category.save()
            return redirect("admin_categories")

    return render(
        request,
        "store/admin_panel/edit_category.html",
        {"category": category}
    )

@login_required(login_url="login")
# @staff_member_required
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect("admin_categories")

@login_required(login_url="login")
# @staff_member_required
def admin_subcategories(request):
    subcategories = SubCategory.objects.select_related("category").all()
    return render(
        request,
        "store/admin_panel/subcategories.html",
        {"subcategories": subcategories}
    )

@login_required(login_url="login")
# @staff_member_required
def add_subcategory(request):
    categories = Category.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        category_id = request.POST.get("category")

        if name and category_id:
            SubCategory.objects.create(
                name=name,
                category_id=category_id
            )
            return redirect("admin_subcategories")

    return render(
        request,
        "store/admin_panel/add_subcategory.html",
        {"categories": categories}
    )

@login_required(login_url="login")
# @staff_member_required
def edit_subcategory(request, pk):
    subcategory = get_object_or_404(SubCategory, pk=pk)
    categories = Category.objects.all()

    if request.method == "POST":
        subcategory.name = request.POST.get("name")
        subcategory.category_id = request.POST.get("category")
        subcategory.save()
        return redirect("admin_subcategories")

    return render(
        request,
        "store/admin_panel/edit_subcategory.html",
        {
            "subcategory": subcategory,
            "categories": categories
        }
    )


@login_required(login_url="login")
# @staff_member_required
def delete_subcategory(request, pk):
    subcategory = get_object_or_404(SubCategory, pk=pk)
    subcategory.delete()
    return redirect("admin_subcategories")



def create_order(request):
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    order = client.order.create({
        "amount": 500 * 100,   # amount in paise
        "currency": "INR",
        "payment_capture": 1
    })

    return JsonResponse(order)

       
@csrf_exempt
def verify_payment(request):
    if request.method == "POST":
        data = json.loads(request.body)

        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )

        try:
            # 🔐 Verify Razorpay signature
            client.utility.verify_payment_signature({
                "razorpay_order_id": data["razorpay_order_id"],
                "razorpay_payment_id": data["razorpay_payment_id"],
                "razorpay_signature": data["razorpay_signature"]
            })

            # ✅ PAYMENT VERIFIED
            user_id = data.get("user_id")
            total_amount = data.get("amount")

            user = User.objects.get(id=user_id)

            # 🧾 CREATE ORDER
            order = Order.objects.create(
                user=user,
                total_amount=total_amount,
                status="paid",
                address=data.get("address")
            )

            return JsonResponse({
                "status": "success",
                "order_id": order.id
            })

        except Exception as e:
            print("❌ PAYMENT FAILED:", e)
            return JsonResponse({"status": "failed"})


# store/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category, SubCategory

# store/views.py

def admin_products(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    subcategories = SubCategory.objects.all()

    category_id = request.GET.get("category")
    subcategory_id = request.GET.get("subcategory")

    if category_id:
        products = products.filter(category_id=category_id)
        subcategories = subcategories.filter(category_id=category_id)

    if subcategory_id:
        products = products.filter(subcategory_id=subcategory_id)

    return render(request, "store/admin_panel/products.html", {
        "products": products,
        "categories": categories,
        "subcategories": subcategories,
    })


def add_product(request):
    categories = Category.objects.all()
    subcategories = SubCategory.objects.all()

    if request.method == "POST":
        Product.objects.create(
            name=request.POST["name"],
            price=request.POST["price"],
            category_id=request.POST["category"],
            subcategory_id=request.POST["subcategory"]
        )
        return redirect("admin_products")

    return render(request, "store/admin_panel/add_product.html", {
        "categories": categories,
        "subcategories": subcategories,
    })


def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    categories = Category.objects.all()
    subcategories = SubCategory.objects.all()

    if request.method == "POST":
        product.name = request.POST["name"]
        product.price = request.POST["price"]
        product.category_id = request.POST["category"]
        product.subcategory_id = request.POST["subcategory"]
        product.save()
        return redirect("admin_products")

    return render(request, "store/admin_panel/edit_product.html", {
        "product": product,
        "categories": categories,
        "subcategories": subcategories
    })


def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect("admin_products")



from .models import Product, Gallery
from django.shortcuts import render, redirect

def admin_gallery(request):
    gallery = Gallery.objects.all()
    return render(request, 'store/admin_panel/gallery.html', {'gallery': gallery})

def admin_add_gallery(request):
    products = Product.objects.all()

    if request.method == "POST":
        product_id = request.POST.get("product")
        image = request.FILES.get("image")

        product = Product.objects.get(id=product_id)

        gallery = Gallery.objects.filter(product=product).first()

        if gallery:
            gallery.image = image
            gallery.save()
        else:
            Gallery.objects.create(product=product, image=image)

        return redirect('admin_gallery')

    return render(request, "store/admin_panel/add_gallery.html", {"products": products})


from django.db.models import Sum
from .models import OrderItem   # use your order item model name

from django.db.models import Sum, F, DecimalField, ExpressionWrapper
from django.contrib.auth.decorators import login_required
# from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, F, ExpressionWrapper, DecimalField

from django.db.models import Sum, F
@login_required(login_url="login")
# @staff_member_required
def productwise_report(request):
    product_data = (
        OrderItem.objects
        .filter(order__status__in=["delivered", "shipped", "processing"])
        # .filter(order__status="delivered")
        .values('product__name')
        .annotate(
            total_quantity=Sum('quantity'),
            total_sales=Sum(F('quantity') * F('price'))
        )
        .order_by('-total_quantity')
    )

    return render(request, 'store/admin_panel/productwise_report.html', {
        'product_data': product_data
    })


from django.db.models import Sum, F
from openpyxl import Workbook
from django.http import HttpResponse

def productwise_excel(request):

    report_data = (
        OrderItem.objects
        .values('product__name')   # ✅ FIX
        .annotate(
            total_quantity=Sum('quantity'),
            total_sales=Sum(F('quantity') * F('price'))
        )
    )

    wb = Workbook()
    ws = wb.active
    ws.title = "Productwise Report"

    ws.append(["Product", "Total Quantity", "Total Sales"])

    for item in report_data:
        ws.append([
            item['product__name'],   # ✅ FIX
            item['total_quantity'],
            item['total_sales']
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=Productwise_Report.xlsx'

    wb.save(response)
    return response




from django.db.models import Sum
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import TableStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import io
from django.db.models import Sum, F, ExpressionWrapper, DecimalField

@login_required(login_url="login")
def productwise_pdf(request):

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=pagesizes.A4)
    elements = []

    styles = getSampleStyleSheet()

    heading_style = ParagraphStyle(
        name='CenterHeading',
        parent=styles['Heading1'],
        alignment=1,
        fontSize=20,
        textColor=colors.HexColor("#E75480"),
        spaceAfter=20
    )

    elements.append(Paragraph("Product Wise Report", heading_style))
    elements.append(Spacer(1, 20))

    data = [["Product", "Total Quantity", "Total Sales"]]
    report_data = (
    OrderItem.objects
    .filter(order__status__in=["delivered", "shipped", "processing"])  # ✅ ADD THIS LINE
    .values("product__name")
    .annotate(
        total_quantity=Sum("quantity"),
        total_sales=Sum(
            ExpressionWrapper(
                F("price") * F("quantity"),
                output_field=DecimalField()
            )
        )
    )
    .order_by("-total_quantity")   # ✅ MATCH WEB VIEW
)
   
    for item in report_data:
        data.append([
        item["product__name"],   # ✅ FIX
        item["total_quantity"],
        f"₹ {item['total_sales']:.2f}"
    ])


    table = Table(data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#F8BBD0")),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ALIGN', (2, 1), (2, -1), 'RIGHT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')



from django.utils import timezone
from django.db.models import Count
from django.db.models.functions import TruncDate
from datetime import timedelta


@login_required(login_url="login")
# @staff_member_required
def admin_dashboard(request):
    today = timezone.now().date()
    last_7_days = today - timedelta(days=6)

    orders_per_day = (
        Order.objects
        .filter(created_at__date__gte=last_7_days)
        .annotate(day=TruncDate("created_at"))
        .values("day")
        .annotate(total=Count("id"))
        .order_by("day")
    )
     
    context = {
        "users_count": User.objects.count(),
        "products_count": Product.objects.count(),
        "categories_count": Category.objects.count(),
        "orders_count": Order.objects.count(),
        "feedback_count": Feedback.objects.count(),
        

        "recent_orders": Order.objects.order_by("-created_at")[:5],

        # 👇 chart data
        "orders_chart_labels": [o["day"].strftime("%d %b") for o in orders_per_day],
        "orders_chart_data": [o["total"] for o in orders_per_day],
    }

    return render(request, "store/admin_panel/dashboard.html", context)
def load_subcategories(request):
    category_id = request.GET.get("category_id")
    subcategories = SubCategory.objects.filter(category_id=category_id)

    data = list(subcategories.values("id", "name"))
    return JsonResponse(data, safe=False)


from django.shortcuts import redirect, get_object_or_404
from django.views.decorators.http import require_POST
from store.models import Order

@require_POST
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    status = request.POST.get("status")
    if status:
        order.status = status
        order.save()
    return redirect("admin_orders")


from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from .models import Order
from datetime import datetime
from django.contrib.auth.decorators import login_required
@login_required(login_url="login")
# @login_required
def generate_invoice(request, order_id):
    if request.user.is_staff:
        order = get_object_or_404(Order, id=order_id)
    else:
        order = get_object_or_404(Order, id=order_id, user=request.user)
    # order = get_object_or_404(Order, id=order_id, user=request.user)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Invoice_Order_{order.id}.pdf"'

    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    p.setFont("Helvetica-Bold", 18)
    p.drawString(200, height - 50, "Floret Hub Invoice")

    p.setFont("Helvetica", 12)
    p.drawString(50, height - 100, f"Invoice No: {order.id}")
    p.drawString(50, height - 120, f"Customer: {order.user.username}")
    p.drawString(50, height - 140, f"Order Date: {order.created_at.strftime('%d %b %Y')}")
    p.drawString(50, height - 160, f"Status: {order.status.upper()}")

    p.line(50, height - 180, width - 50, height - 180)

    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, height - 210, "Description")
    p.drawString(400, height - 210, "Amount")

    p.setFont("Helvetica", 12)
    p.drawString(50, height - 240, "Order Total")
    p.drawString(400, height - 240, f"₹ {order.total_amount}")

    p.line(50, height - 270, width - 50, height - 270)
    p.drawString(50, height - 300, "Thank you for shopping with Floret Hub")

    p.showPage()
    p.save()

    return response

from django.shortcuts import render, get_object_or_404, redirect
from .models import Product

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})

from django.http import JsonResponse
from django.views.decorators.http import require_POST

@require_POST
def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart
    request.session.modified = True

    cart_count = sum(cart.values())

    return JsonResponse({
        "success": True,
        "cart_count": cart_count
    })


def buy_now(request, id):
    product = get_object_or_404(Product, id=id)

    # store product in session (for checkout)
    request.session['buy_now'] = {
        'id': product.id,
        'name': product.name,
        'price': float(product.price),
        'quantity': 1
    }

    return redirect('checkout')  # your checkout page url name
from django.contrib.auth.decorators import login_required    
# from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Order
@login_required(login_url="login")
# @staff_member_required
def view_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "store/admin_panel/order_view.html", {
        "order": order
    })
@login_required(login_url="login")
# @staff_member_required
def delete_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.delete()
    return redirect("admin_orders")



from .models import DeliveryPerson, Order

from .models import Profile

def customer_list(request):
    customers = User.objects.filter(is_staff=False, is_superuser=False)
    return render(request, 'store/admin_panel/customers.html', {
        'customers': customers
    })
@login_required(login_url="login")
# @staff_member_required
def delivery_list(request):
    delivery_persons = DeliveryPerson.objects.all()
    return render(request, 'store/admin_panel/delivery.html', {
        'delivery_persons': delivery_persons
    })


from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .models import DeliveryPerson

def delivery_login(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            try:
                delivery = DeliveryPerson.objects.get(user=user)
                login(request, user)
                return redirect("delivery_dashboard")
            except DeliveryPerson.DoesNotExist:
                error = "You are not a delivery person."
        else:
            error = "Invalid username or password."

    return render(request, "store/delivery_login.html", {"error": error})

from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from .models import DeliveryPerson
from .models import Order

@login_required
def delivery_dashboard(request):

    # Get orders assigned to this delivery user
    orders = Order.objects.filter(
        delivery_person=request.user
    ).order_by('-created_at')

    # Count assigned orders (not delivered yet)
    assigned_count = orders.filter(status='assigned').count()

    # Delivered orders
    delivered_orders = orders.filter(status='delivered').count()

    # Earnings calculation
    earning_per_order = 50  # or whatever fixed value
    total_earnings = delivered_orders * earning_per_order

    context = {
        "orders": orders,
        "assigned_count": assigned_count,
        "delivered_orders": delivered_orders,
        "earning_per_order": earning_per_order,
        "total_earnings": total_earnings,
    }

    return render(request, "delivery/dashboard.html", context)


from django.db.models import Sum
from django.db.models import Sum
@login_required(login_url="login")
# @staff_member_required
def datewise_report(request):
    orders = None
    total = 0
    start = None
    end = None

    if request.method == "POST":
        start = request.POST.get("start_date")
        end = request.POST.get("end_date")

        if start and end:
            orders = Order.objects.filter(
             created_at__date__range=[start, end],
             status="Delivered"   # ✅ add this
            )
            

            total = orders.aggregate(
                Sum("total_amount")
            )["total_amount__sum"] or 0

    return render(request, "store/admin_panel/datewise_report.html", {
        "orders": orders,
        "total": total,
        "start": start,
        "end": end
    })



from django.db.models import Sum
from openpyxl import Workbook
from django.http import HttpResponse
from django.shortcuts import redirect

def datewise_excel(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    if not start_date or not end_date:
        return redirect('datewise_report')
    orders = Order.objects.filter(
        created_at__date__range=[start_date, end_date],
        status="Delivered"
            )
    # orders = Order.objects.filter(
    #     created_at__date__range=[start_date, end_date]
    # )

    wb = Workbook()
    ws = wb.active
    ws.title = "Datewise Report"

    ws.append(["Order ID", "User", "Date", "Amount", "Status"])

    total_amount = 0

    for order in orders:
        ws.append([
            order.id,
            order.user.username,
            order.created_at.strftime("%Y-%m-%d %H:%M"),
            order.total_amount,
            order.status
        ])
        total_amount += order.total_amount

    ws.append([])
    ws.append(["", "", "Total", total_amount, ""])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=Datewise_Report.xlsx'

    wb.save(response)
    return response

from datetime import datetime
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import TableStyle
from reportlab.lib import colors
import io
@login_required(login_url="login")
# @staff_member_required
def datewise_pdf(request):

    # ✅ Correct parameter names
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=pagesizes.A4)
    elements = []

    styles = getSampleStyleSheet()

    # ✅ Center Heading
    heading_style = ParagraphStyle(
        name='CenterHeading',
        parent=styles['Heading1'],
        alignment=1,
        fontSize=20,
        textColor=colors.HexColor("#E75480"),
        spaceAfter=20
    )

    elements.append(Paragraph("Datewise Report", heading_style))

    # ✅ Show selected dates properly
    elements.append(
        Paragraph(f"From: {start_date}  To: {end_date}", styles["Normal"])
    )

    elements.append(Spacer(1, 20))

    data = [["Order ID", "Date", "Customer", "Total Amount"]]

    orders = Order.objects.filter(
        created_at__date__range=[start_date, end_date],  # ✅ FIXED
        status="Delivered"
    )

    for order in orders:
        data.append([
            order.id,
            order.created_at.strftime("%d-%m-%Y"),
            order.user.username,
            f"₹ {order.total_amount:.2f}"
        ])

    table = Table(data, colWidths=[1*inch, 1.5*inch, 2*inch, 1.5*inch])

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#F8BBD0")),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ALIGN', (3, 1), (3, -1), 'RIGHT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')


from django.db.models.functions import TruncMonth
from django.db.models import Count, Sum
from django.contrib.auth.decorators import login_required
# from django.contrib.admin.views.decorators import staff_member_required
@login_required(login_url="login")
# @staff_member_required
def monthwise_report(request):
    data = (
        Order.objects
        .filter(status="Delivered") 
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(
            total_orders=Count("id"),
            total_revenue=Sum("total_amount")
        )
        .order_by("month")
    )

    return render(request, "store/admin_panel/monthwise_report.html", {
        "data": data
    })
from django.db.models import Count, Sum
from openpyxl import Workbook
from django.http import HttpResponse
from django.shortcuts import redirect
from openpyxl import Workbook
from django.http import HttpResponse
@login_required(login_url="login")
# @staff_member_required
def monthwise_excel(request):

    data = (
        Order.objects
        .filter(status="Delivered") 
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(
            total_orders=Count("id"),
            total_revenue=Sum("total_amount")
        )
        .order_by("month")
    )

    wb = Workbook()
    ws = wb.active
    ws.title = "Monthwise Report"

    # Header
    ws.append(["Month", "Total Orders", "Total Revenue"])

    import calendar

    for item in data:
        month_date = item["month"]
        month_name = calendar.month_name[month_date.month]

        ws.append([
            f"{month_name} {month_date.year}",
            item["total_orders"],
            item["total_revenue"] or 0
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = "attachment; filename=Monthwise_Report.xlsx"

    wb.save(response)
    return response

from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import pagesizes
from reportlab.platypus import TableStyle
from reportlab.lib.units import inch
import io
from datetime import datetime
@login_required(login_url="login")
# @staff_member_required
def monthwise_pdf(request):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=pagesizes.A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    elements = []

    styles = getSampleStyleSheet()

    # ✅ Centered & Styled Heading
    heading_style = ParagraphStyle(
        name='CenterHeading',
        parent=styles['Heading1'],
        alignment=1,  # center
        fontSize=20,
        textColor=colors.HexColor("#E75480"),  # pink shade
        spaceAfter=20
    )

    elements.append(Paragraph("Monthwise Report", heading_style))

    # ✅ Generated Date
    date_style = ParagraphStyle(
        name='DateStyle',
        parent=styles['Normal'],
        alignment=1,
        fontSize=10,
        textColor=colors.grey
    )

    elements.append(
        Paragraph(f"Generated on: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}", date_style)
    )

    elements.append(Spacer(1, 20))

    # ✅ Table Header
    data = [["Month", "Total Orders", "Total Revenue"]]

    report_data = (
        Order.objects
        .filter(status="Delivered") 
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(
            total_orders=Count("id"),
            total_revenue=Sum("total_amount")
        )
        .order_by("month")
    )

    for item in report_data:
        data.append([
            item["month"].strftime("%B %Y"),
            item["total_orders"],
            f"₹ {item['total_revenue']:.2f}"
        ])

    table = Table(data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])

    table.setStyle(TableStyle([
        # Header styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#F8BBD0")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),

        # Grid
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),

        # Padding
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')




from django.db.models import Count
@login_required(login_url="login")
# @staff_member_required
def userwise_report(request):
    data = (
        Order.objects
        .filter(status="Delivered") 
        .values("user__username")
        .annotate(
            total_orders=Count("id"),
            total_spent=Sum("total_amount")
        )
        .order_by("-total_orders")
    )

    return render(request, "store/admin_panel/userwise_report.html", {
        "data": data
    })

from django.db.models import Count, Sum
from openpyxl import Workbook
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required
@login_required(login_url="login")
# @staff_member_required
def userwise_excel(request):

    data = (
        Order.objects
        .filter(status="Delivered") 
        .values("user__username")
        .annotate(
            total_orders=Count("id"),
            total_spent=Sum("total_amount")
        )
        .order_by("-total_orders")
    )

    wb = Workbook()
    ws = wb.active
    ws.title = "Userwise Report"

    # Header
    ws.append(["Username", "Total Orders", "Total Spent"])

    for item in data:
        ws.append([
            item["user__username"],
            item["total_orders"],
            item["total_spent"] or 0
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = "attachment; filename=Userwise_Report.xlsx"

    wb.save(response)
    return response

from django.db.models import Count, Sum
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import TableStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
import io
@login_required(login_url="login")
# @staff_member_required
def userwise_pdf(request):

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=pagesizes.A4)
    elements = []

    styles = getSampleStyleSheet()

    # Center Heading
    heading_style = ParagraphStyle(
        name='CenterHeading',
        parent=styles['Heading1'],
        alignment=1,
        fontSize=20,
        textColor=colors.HexColor("#E75480"),
        spaceAfter=20
    )

    elements.append(Paragraph("Userwise Report", heading_style))
    elements.append(Spacer(1, 20))

    data = [["Username", "Total Orders", "Total Spent"]]

    report_data = (
        Order.objects
        .filter(status="Delivered") 
        .values("user__username")
        .annotate(
            total_orders=Count("id"),
            total_spent=Sum("total_amount")
        )
        .order_by("-total_orders")
    )

    for item in report_data:
        data.append([
            item["user__username"],
            item["total_orders"],
            f"₹ {item['total_spent']:.2f}"
        ])

    table = Table(data, colWidths=[2*inch, 1.5*inch, 1.5*inch])

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#F8BBD0")),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ALIGN', (2, 1), (2, -1), 'RIGHT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')
