# Tiffin Management System

A comprehensive Django-based tiffin management system with customer and admin dashboards.

## Features

### Customer Features
- User registration and login
- Browse available food items
- Place orders with delivery details
- Track order status in real-time
- View order history
- Submit feedback after delivery

### Admin Features
- Admin dashboard with statistics
- Manage food items (Add, Edit, Delete)
- View and manage all customers
- Manage orders and update order status
- View payment records
- View customer feedback

## Order Status Flow
1. **PENDING** - Order placed, awaiting admin confirmation
2. **ACCEPTED** - Order accepted by admin
3. **PREPARING** - Food is being prepared
4. **OUT_FOR_DELIVERY** - Order is out for delivery
5. **DELIVERED** - Order delivered successfully
6. **CANCELLED** - Order cancelled

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Create a virtual environment** (recommended):
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. **Install dependencies**:
```bash
pip install django pillow
```

4. **Run migrations**:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create a superuser** (for admin access):
```bash
python manage.py createsuperuser
```
   - When creating the superuser, you'll need to set up a UserProfile with role='admin' through Django admin or by creating it manually.

6. **Create admin user profile**:
   - After creating superuser, go to Django admin panel
   - Navigate to User Profiles
   - Find your user and set role to 'admin'

7. **Run the development server**:
```bash
python manage.py runserver
```

8. **Access the application**:
   - Home page: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/
   - Customer login: http://127.0.0.1:8000/login/
   - Customer register: http://127.0.0.1:8000/register/

## Project Structure

```
tiffin/
├── management/          # Main app
│   ├── models.py       # Database models
│   ├── views.py        # View functions
│   ├── forms.py        # Django forms
│   ├── urls.py         # URL routing
│   ├── admin.py        # Admin configuration
│   └── signals.py      # Django signals
├── templates/          # HTML templates
│   └── management/
├── static/             # Static files (CSS, JS, images)
├── media/              # User uploaded files (created automatically)
└── tiffin/             # Project settings
    ├── settings.py
    └── urls.py
```

## Usage

### For Customers:
1. Register a new account or login
2. Browse available food items
3. Click "Order Now" on any food item
4. Fill in delivery details and payment method
5. Place order
6. Track order status in "My Orders"
7. Submit feedback after delivery

### For Admins:
1. Login through Django admin panel (http://127.0.0.1:8000/admin/)
2. Access admin dashboard at http://127.0.0.1:8000/admin/dashboard/
3. Manage food items, orders, customers, payments, and feedback

## Technologies Used

- **Django 5.2.6** - Web framework
- **Bootstrap 5.3** - Frontend framework
- **SQLite** - Database (default)
- **Pillow** - Image processing

## Notes

- Make sure to set `DEBUG = False` and configure proper `ALLOWED_HOSTS` for production
- Configure proper database settings for production (PostgreSQL recommended)
- Set up proper static file serving for production
- Configure media file storage (AWS S3 recommended for production)

## License

This project is open source and available for educational purposes.

