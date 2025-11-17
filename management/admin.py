from django.contrib import admin
from .models import UserProfile, FoodItem, Order, Payment, Feedback


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'mobile', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['user__username', 'user__email', 'mobile']


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'is_available', 'created_at']
    list_filter = ['is_available', 'created_at']
    search_fields = ['name', 'description']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'customer', 'food_item', 'quantity', 'total_price',
        'status', 'delivery_boy_name', 'delivery_boy_mobile', 'created_at'
    ]

    list_filter = ['status', 'payment_method', 'created_at']

    search_fields = [
        'customer__username',
        'food_item__name',
        'delivery_boy_name',
        'delivery_boy_mobile'
    ]

    readonly_fields = ['created_at', 'updated_at']

    # This allows editing delivery boy fields directly in admin
    list_editable = ['delivery_boy_name', 'delivery_boy_mobile']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'amount', 'payment_method', 'payment_status', 'created_at']
    list_filter = ['payment_status', 'payment_method', 'created_at']
    search_fields = ['order__id', 'transaction_id']


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'customer', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['customer__username', 'comment']
