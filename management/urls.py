from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
    path('register/', views.customer_register, name='register'),
    path('login/', views.customer_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Customer Views
    path('customer/dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('customer/order/<int:food_id>/', views.place_order, name='place_order'),
    path('customer/orders/', views.my_orders, name='my_orders'),
    path('customer/order/<int:order_id>/detail/', views.order_detail, name='order_detail'),
    
    # Admin Views
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/food-items/', views.manage_food_items, name='manage_food_items'),
    path('admin/food-items/add/', views.add_food_item, name='add_food_item'),
    path('admin/food-items/<int:food_id>/edit/', views.edit_food_item, name='edit_food_item'),
    path('admin/food-items/<int:food_id>/delete/', views.delete_food_item, name='delete_food_item'),
    path('admin/customers/', views.manage_customers, name='manage_customers'),
    path('admin/orders/', views.manage_orders, name='manage_orders'),
    path('admin/orders/<int:order_id>/update/', views.update_order_status, name='update_order_status'),
    path('admin/payments/', views.view_payments, name='view_payments'),
    path('admin/feedback/', views.view_feedback, name='view_feedback'),
]

