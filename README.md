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


---

## 🚀 Deploy to Vercel (Production)

This project is fully configured for deployment on **Vercel** using a serverless Django WSGI function.

### Step 1 — Push your code to GitHub
The deployment files are already in the repo. Make sure everything is committed and pushed:
```bash
git add .
git commit -m "Production-ready for Vercel"
git push origin main
```
Your repo: `https://github.com/parthu7990/Restaurant-Management-System`

### Step 2 — Create a PostgreSQL database
Vercel's filesystem is ephemeral (read-only & temporary), so **SQLite will NOT work** in production. You need a managed PostgreSQL database. Free options:

| Provider | Where | How to get the URL |
|----------|-------|--------------------|
| **Vercel Postgres** | https://vercel.com/docs/storage/vercel-postgres | Create a Postgres store in Vercel dashboard → copy `DATABASE_URL` |
| **Neon** | https://neon.tech | Free tier → Projects → Connection string → copy the **pooled** URL |
| **Supabase** | https://supabase.com | Create project → Project Settings → Database → Connection string |

Copy the connection string. It looks like:
```
postgresql://user:password@host:5432/dbname
```

### Step 3 — Import the project into Vercel
1. Go to **https://vercel.com/new**
2. Click **Import** next to your **Restaurant-Management-System** GitHub repo.
3. If you haven't connected GitHub, connect your account and give Vercel repo access.
4. **Framework Preset:** choose **Other** (not Django — Vercel will use the `vercel.json` config).
5. Vercel will auto-detect the build from `vercel.json`. Leave these at defaults:
   - **Build Command:** (empty / auto)
   - **Output Directory:** (empty)
   - **Install Command:** (empty / auto)

### Step 4 — Add Environment Variables
Before deploying, add these in **Project → Settings → Environment Variables** (apply to *Production* and *Preview*):

| Variable | Value |
|----------|-------|
| `SECRET_KEY` | A long random string (e.g. `django-insecure-` + 50 random chars) |
| `DJANGO_DEBUG` | `False` |
| `ALLOWED_HOSTS` | `restaurant-management-system.vercel.app,.vercel.app` |
| `CSRF_TRUSTED_ORIGINS` | `https://restaurant-management-system.vercel.app` |
| `DATABASE_URL` | Your Postgres connection string |
| `RAZORPAY_KEY_ID` | Your Razorpay key ID |
| `RAZORPAY_KEY_SECRET` | Your Razorpay secret |
| `EMAIL_BACKEND` | `django.core.mail.backends.smtp.EmailBackend` *(optional)* |
| `EMAIL_HOST_USER` | Your SMTP email *(optional)* |
| `EMAIL_HOST_PASSWORD` | Your SMTP app password *(optional)* |

> Replace `restaurant-management-system` with your actual Vercel project name.

### Step 5 — Deploy your app
1. Click **Deploy**.
2. Vercel builds the project (installs `requirements.txt`, runs `migrate`, runs `collectstatic`).
3. On the first request, the `wsgi.py` cold-start hook automatically applies any remaining migrations.
4. Once deployed, you'll get a URL like `https://restaurant-management-system-xxxx.vercel.app`.

### Step 6 — Create the admin user & seed data
The database is empty after deploy. You need to create the admin user. Two options:

**Option A — Run seed locally (recommended for initial data):**
```bash
# temporarily point to your production DB
python scripts/seed.py      # creates 30 menu items + admin/admin123
```

**Option B — Create via production shell (use Vercel CLI):**
```bash
npm i -g vercel
vercel env pull
vercel dev
```
Then in a terminal with the same env:
```bash
python manage.py migrate
python manage.py createsuperuser
```

**Option C — Simplest:** In the Vercel dashboard, open the **"Functions"** log and run a one-off. Or, temporarily set `DJANGO_DEBUG=True`, deploy, visit `/admin-dashboard/`, and use the built-in setup.

Then log in at: `https://your-app.vercel.app/admin-dashboard/login/`

### Step 7 — Set up a custom domain (optional)
1. In **Project → Settings → Domains**, add your domain.
2. Follow Vercel's DNS instructions (add a `CNAME` / `A` record).
3. Update `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` env vars to include your domain.
4. Redeploy.

### Step 8 — Create a Production superuser (built-in Django admin)
If you want Django's built-in `/admin/` route, add `django.contrib.admin` to `INSTALLED_APPS` and create a superuser. The custom admin panel is available at `/admin-dashboard/`.

### ✅ Files configured for Vercel
- `vercel.json` — routes `/static/*` to static files and everything else to the WSGI serverless function.
- `build_files.sh` — convenience build script (optional; you can use the inline build command instead).
- `requirements.txt` — clean UTF-8 with production dependencies (`psycopg`, `whitenoise`, `dj-database-url`).
- `gwalia_sweets/wsgi.py` — cold-start migration hook so DB schema is always up to date.
- `.gitignore` — excludes secrets, DB, caches, and venv.

### ⚠️ Important notes
- **Media uploads won't persist** on Vercel (serverless filesystem is ephemeral). The menu currently uses URL-based images (Unsplash), which works fine. For persistent uploads later, use cloud storage (Cloudinary, Supabase Storage, or Backblaze B2).
- **Sessions** use the database backend, so they work across serverless functions.
- **Razorpay** webhooks/callbacks must point to `https://your-app.vercel.app/orders/payment-success/`.
