# 🪔 Gwalia Sweets & Restaurant — Complete Setup Guide

## Project Structure
```
gwalia_sweets/
├── apps/
│   ├── menu/          # Menu items, home, contact views
│   ├── orders/        # Cart, checkout, payments, reviews
│   ├── users/         # Auth: signup, login, profile
│   └── admin_panel/   # Custom admin dashboard
├── templates/
│   ├── base.html
│   ├── home/          # index.html, contact.html
│   ├── menu/          # menu.html
│   ├── orders/        # cart, checkout, confirmation, history
│   ├── users/         # login, signup, profile
│   └── admin_panel/   # login, dashboard, menu, orders, payments, reviews, messages
├── static/            # CSS, JS, images
├── media/             # Uploaded images
├── scripts/seed.py    # Sample data
├── gwalia_sweets/     # settings, urls, wsgi
├── db.sqlite3
└── README.md
```

---

## ⚡ Quick Start (5 minutes)

### 1. Install Python dependencies
```bash
pip install django razorpay pillow python-dotenv
```

### 2. Setup the project
```bash
cd gwalia_sweets
python manage.py makemigrations
python manage.py migrate
python scripts/seed.py        # Loads 30 menu items + admin user
python manage.py runserver
```

### 3. Open in browser
- 🏠 **Website**: http://127.0.0.1:8000/
- 🔧 **Admin Panel**: http://127.0.0.1:8000/admin-dashboard/login/

### 4. Admin Login
```
Username: admin
Password: admin123
```

---

## 🔑 Environment Variables (Optional)

Create a `.env` file in the project root:
```env
SECRET_KEY=your-super-secret-django-key
RAZORPAY_KEY_ID=rzp_test_xxxxxxxxxxxxx
RAZORPAY_KEY_SECRET=your_razorpay_secret
```

---

## 💳 Razorpay Setup

1. Sign up at https://razorpay.com (free test account)
2. Go to **Settings → API Keys**
3. Generate test API keys
4. Add to `.env` file or `settings.py`
5. Test payments use card: `4111 1111 1111 1111`, CVV: any 3 digits, Expiry: any future date

---

## 📋 All URLs

| Page | URL |
|------|-----|
| Home | `/` |
| Menu | `/menu/` |
| Menu (filtered) | `/menu/?category=sweets` |
| Cart | `/orders/cart/` |
| Checkout | `/orders/checkout/` |
| Order Confirmation | `/orders/confirmation/<id>/` |
| Order History | `/orders/history/` |
| Login | `/users/login/` |
| Signup | `/users/signup/` |
| Profile | `/users/profile/` |
| Contact | `/contact/` |
| Admin Login | `/admin-dashboard/login/` |
| Admin Dashboard | `/admin-dashboard/` |
| Admin Menu | `/admin-dashboard/menu/` |
| Admin Orders | `/admin-dashboard/orders/` |
| Admin Payments | `/admin-dashboard/payments/` |
| Admin Reviews | `/admin-dashboard/reviews/` |
| Admin Messages | `/admin-dashboard/messages/` |

---

## 🍽️ Menu Categories
- `main_course` — Dal Makhani, Paneer dishes, Chole etc.
- `breads` — Naan, Roti, Puri, Paratha
- `rice` — Biryani, Pulao, Khichdi
- `snacks` — Samosa, Dhokla, Bhel Puri
- `sweets` — Jalebi, Gulab Jamun, Kaju Katli
- `beverages` — Lassi, Chai, Thandai

---

## 🔐 Security Notes
- CSRF protection enabled on all forms
- Session-based cart (no login needed for cart)
- Login required for checkout
- Admin panel uses separate session-based auth
- Razorpay signature verification on payment callback
- Passwords hashed with Django's PBKDF2

---

## 🚀 Production Deployment

### Update settings.py:
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = os.environ.get('SECRET_KEY')  # Use env var
```

### Collect static files:
```bash
python manage.py collectstatic
```

### Use PostgreSQL (recommended):
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'gwalia_db',
        'USER': 'db_user',
        'PASSWORD': 'db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## 📱 Features Checklist

### User Features
- [x] Beautiful home page with hero, categories, featured dishes
- [x] Dynamic menu with AJAX category filtering
- [x] Item modal with quick view and add-to-cart
- [x] Session-based cart (no login needed)
- [x] User registration & login
- [x] Checkout with delivery details
- [x] Razorpay payment integration
- [x] Order confirmation page
- [x] Order history for logged-in users
- [x] User profile management
- [x] Review submission with star ratings
- [x] Contact form
- [x] WhatsApp chat button
- [x] Toast notifications
- [x] Loading spinner
- [x] Mobile responsive design

### Admin Features
- [x] Custom admin login (separate from user login)
- [x] Dashboard with Chart.js analytics
- [x] Daily orders bar chart
- [x] Order status doughnut chart
- [x] Menu CRUD (add/edit/delete with images)
- [x] Order management with status updates
- [x] Payment tracking with Razorpay IDs
- [x] Review approval/rejection
- [x] Contact messages viewer
- [x] Sidebar navigation
- [x] Dark theme admin UI

---

## 🛠️ Tech Stack
- **Backend**: Django 4.x, Python 3.x
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Frontend**: Bootstrap 5, Font Awesome 6
- **Fonts**: Playfair Display + Poppins
- **Payments**: Razorpay API
- **Charts**: Chart.js 4
- **Images**: Unsplash (real food photos)

---
[Live Website Prewiew:](https://restaurant-management-system-nmfi.onrender.com/)
[Admin Panel Link:](https://restaurant-management-system-nmfi.onrender.com/admin-dashboard/)
## 📞 Support
For issues or customizations, check Django docs at https://docs.djangoproject.com
