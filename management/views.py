from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from .models import FoodItem, Order, Payment, Feedback, UserProfile
from .forms import CustomerRegistrationForm, OrderForm, FeedbackForm, FoodItemForm


def is_admin(user):
    try:
        return user.userprofile.role == 'admin'
    except:
        return False


def home(request):
    """Home page with login/register options"""
    return render(request, 'management/home.html')


def customer_register(request):
    """Customer registration"""
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        form = CustomerRegistrationForm()
    return render(request, 'management/register.html', {'form': form})


def customer_login(request):
    """Customer login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            try:
                profile = user.userprofile
                if profile.role == 'customer':
                    login(request, user)
                    return redirect('customer_dashboard')
                else:
                    messages.error(request, 'Please use admin login for admin accounts.')
            except:
                messages.error(request, 'User profile not found.')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'management/login.html')


@login_required
def customer_dashboard(request):
    """Customer dashboard - Food list"""
    food_items = FoodItem.objects.filter(is_available=True)
    return render(request, 'management/customer_dashboard.html', {'food_items': food_items})


@login_required
def place_order(request, food_id):
    """Place order for a food item"""
    food_item = get_object_or_404(FoodItem, id=food_id, is_available=True)
    
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.customer = request.user
            order.food_item = food_item
            order.total_price = food_item.price * order.quantity
            order.save()
            
            # Create payment record
            Payment.objects.create(
                order=order,
                amount=order.total_price,
                payment_method=order.payment_method,
                payment_status='PENDING' if order.payment_method == 'COD' else 'PENDING'
            )
            
            messages.success(request, f'Order placed successfully! Order ID: #{order.id}')
            return redirect('my_orders')
    else:
        # Pre-fill form with user's profile data if available
        try:
            profile = request.user.userprofile
            initial_data = {
                'food_item': food_item,
                'delivery_address': profile.address,
                'mobile_number': profile.mobile,
            }
        except:
            initial_data = {'food_item': food_item}
        form = OrderForm(initial=initial_data)
    
    return render(request, 'management/place_order.html', {'form': form, 'food_item': food_item})


@login_required
def my_orders(request):
    """Customer's order history"""
    orders = Order.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'management/my_orders.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    """Order detail and feedback"""
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    
    # Check if feedback already exists
    feedback_exists = Feedback.objects.filter(order=order, customer=request.user).exists()
    feedback = None
    if feedback_exists:
        feedback = Feedback.objects.get(order=order, customer=request.user)
    
    if request.method == 'POST' and order.status == 'DELIVERED' and not feedback_exists:
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.order = order
            feedback.customer = request.user
            feedback.save()
            messages.success(request, 'Thank you for your feedback!')
            return redirect('order_detail', order_id=order_id)
    else:
        form = FeedbackForm() if not feedback_exists else None
    
    return render(request, 'management/order_detail.html', {
        'order': order,
        'form': form,
        'feedback': feedback,
        'feedback_exists': feedback_exists
    })


# Admin Views
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard"""
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='PENDING').count()
    total_customers = UserProfile.objects.filter(role='customer').count()
    total_food_items = FoodItem.objects.count()
    
    recent_orders = Order.objects.all()[:10]
    
    context = {
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'total_customers': total_customers,
        'total_food_items': total_food_items,
        'recent_orders': recent_orders,
    }
    return render(request, 'management/admin_dashboard.html', context)


@login_required
@user_passes_test(is_admin)
def manage_food_items(request):
    """Manage food items - List, Add, Edit, Delete"""
    food_items = FoodItem.objects.all()
    return render(request, 'management/manage_food_items.html', {'food_items': food_items})


@login_required
@user_passes_test(is_admin)
def add_food_item(request):
    """Add new food item"""
    if request.method == 'POST':
        form = FoodItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Food item added successfully!')
            return redirect('manage_food_items')
    else:
        form = FoodItemForm()
    return render(request, 'management/add_food_item.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def edit_food_item(request, food_id):
    """Edit food item"""
    food_item = get_object_or_404(FoodItem, id=food_id)
    if request.method == 'POST':
        form = FoodItemForm(request.POST, request.FILES, instance=food_item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Food item updated successfully!')
            return redirect('manage_food_items')
    else:
        form = FoodItemForm(instance=food_item)
    return render(request, 'management/edit_food_item.html', {'form': form, 'food_item': food_item})


@login_required
@user_passes_test(is_admin)
def delete_food_item(request, food_id):
    """Delete food item"""
    food_item = get_object_or_404(FoodItem, id=food_id)
    if request.method == 'POST':
        food_item.delete()
        messages.success(request, 'Food item deleted successfully!')
        return redirect('manage_food_items')
    return render(request, 'management/delete_food_item.html', {'food_item': food_item})


@login_required
@user_passes_test(is_admin)
def manage_customers(request):
    """View all customers"""
    customers = UserProfile.objects.filter(role='customer')
    return render(request, 'management/manage_customers.html', {'customers': customers})


@login_required
@user_passes_test(is_admin)
def manage_orders(request):
    """Manage all orders"""
    orders = Order.objects.all().order_by('-created_at')
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    return render(request, 'management/manage_orders.html', {'orders': orders, 'status_filter': status_filter})


@login_required
@user_passes_test(is_admin)
def update_order_status(request, order_id):
    """Update order status"""
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            
            # Update payment status if delivered
            if new_status == 'DELIVERED':
                try:
                    payment = order.payment
                    payment.payment_status = 'COMPLETED'
                    payment.save()
                except Payment.DoesNotExist:
                    pass
            
            messages.success(request, f'Order status updated to {order.get_status_display()}')
            return redirect('manage_orders')
    
    return render(request, 'management/update_order_status.html', {'order': order})


@login_required
@user_passes_test(is_admin)
def view_payments(request):
    """View all payments"""
    payments = Payment.objects.all().order_by('-created_at')
    return render(request, 'management/view_payments.html', {'payments': payments})


@login_required
@user_passes_test(is_admin)
def view_feedback(request):
    """View all feedback"""
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'management/view_feedback.html', {'feedbacks': feedbacks})
