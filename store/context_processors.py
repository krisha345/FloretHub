
from .models import Category

def categories_processor(request):
    return {
        'all_categories': Category.objects.all()
    }

def cart_count(request):
    cart = request.session.get('cart', {})
    count = 0

    for item in cart.values():
        count += item

    return {
        'cart_count': count
    }