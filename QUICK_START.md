# Quick Start Guide

## Initial Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Run migrations**:
```bash
python manage.py migrate
```

3. **Create superuser** (for admin access):
```bash
python manage.py createsuperuser
```
   - Enter username, email, and password when prompted

4. **Set admin role**:
   - Start the server: `python manage.py runserver`
   - Go to http://127.0.0.1:8000/admin/
   - Login with your superuser credentials
   - Navigate to "User Profiles"
   - Find your user and change the role to "admin"
   - Save

5. **Start the server**:
```bash
python manage.py runserver
```

## Access Points

- **Home Page**: http://127.0.0.1:8000/
- **Customer Login**: http://127.0.0.1:8000/login/
- **Customer Register**: http://127.0.0.1:8000/register/
- **Admin Dashboard**: http://127.0.0.1:8000/admin/dashboard/ (after setting admin role)
- **Django Admin**: http://127.0.0.1:8000/admin/

## First Steps

1. **As Admin**:
   - Login through Django admin
   - Go to admin dashboard
   - Add some food items
   - Start managing orders

2. **As Customer**:
   - Register a new account
   - Browse food items
   - Place an order
   - Track order status

## Testing the System

1. Create a customer account
2. Add food items as admin
3. Place an order as customer
4. Update order status as admin
5. Submit feedback as customer after delivery

