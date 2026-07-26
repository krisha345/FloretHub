from django.contrib import admin
from django.contrib import admin
from .models import Feedback
from .models import DeliveryPerson

# Register your models here.
from .models import (
    Profile,
    Category,
    SubCategory,
    Product,
    Gallery,
    Cart,
    CartItem,
    Order,
    OrderItem,
    Payment,
    Invoice,
    Feedback,
    Report
)

admin.site.register(Profile)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product)
admin.site.register(Gallery)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Payment)
admin.site.register(Invoice)
admin.site.register(DeliveryPerson)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("product_name", "rating", "created_at")
    readonly_fields = ("product_name", "rating", "message", "created_at")

    # ❌ Admin CANNOT add feedback
    def has_add_permission(self, request):
        return False

    # ❌ Admin CANNOT edit feedback
    def has_change_permission(self, request, obj=None):
        return False

    # ❌ Admin CANNOT delete feedback
    def has_delete_permission(self, request, obj=None):
        return False





