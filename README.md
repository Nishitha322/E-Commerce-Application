# ShopElite — Full Stack E-Commerce Application

## Tech Stack
- **Frontend**: HTML5, CSS3, JavaScript ES6, Fetch API
- **Backend**: Django 5 (Function-Based Views)
- **Database**: SQLite
- **Extras**: django-cors-headers

---

## Project Structure

```
ECommerceApplication/
├── Frontend/
│   ├── index.html           — Home page
│   ├── login.html           — Login page
│   ├── register.html        — Customer registration
│   ├── products.html        — Product listing with filters
│   ├── cart.html            — Shopping cart
│   ├── checkout.html        — Checkout & payment
│   ├── orders.html          — Order history & tracking
│   ├── dashboard.html       — Customer dashboard
│   ├── admin-dashboard.html — Admin panel (full CRUD)
│   ├── style.css            — Complete premium UI styles
│   └── script.js            — All Fetch API & app logic
│
└── Backend/
    ├── ecommerce/           — Django project config
    │   ├── settings.py
    │   └── urls.py
    ├── shop/                — Main app
    │   ├── models.py        — Customer, Category, Product, Cart, Order
    │   ├── views.py         — 20 REST API FBVs + dashboard stats
    │   └── urls.py          — All API routes
    ├── manage.py
    ├── seed_data.py         — Seed test data
    └── requirements.txt
```

---

## Setup & Run

### Backend

```bash
cd ECommerceApplication/Backend

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Seed test data
python manage.py seed_data    # or: python3 seed_data.py

# Start server
python manage.py runserver
```

The API is now live at: **http://127.0.0.1:8000/api/**

### Frontend

Open any HTML file directly in a browser, or serve with any static server:

```bash
cd ECommerceApplication/Frontend
python3 -m http.server 5500
```

Then visit: **http://localhost:5500/**

---

## API Endpoints (20 REST APIs)

| Method | URL | Description |
|--------|-----|-------------|
| POST   | /api/customers/add/ | Create customer |
| GET    | /api/customers/ | List all customers |
| PUT    | /api/customers/update/<id>/ | Update customer |
| DELETE | /api/customers/delete/<id>/ | Delete customer |
| POST   | /api/categories/add/ | Create category |
| GET    | /api/categories/ | List categories |
| PUT    | /api/categories/update/<id>/ | Update category |
| DELETE | /api/categories/delete/<id>/ | Delete category |
| POST   | /api/products/add/ | Create product |
| GET    | /api/products/ | List products |
| PUT    | /api/products/update/<id>/ | Update product |
| DELETE | /api/products/delete/<id>/ | Delete product |
| POST   | /api/cart/add/ | Add to cart |
| GET    | /api/cart/ | List cart items |
| PUT    | /api/cart/update/<id>/ | Update cart item |
| DELETE | /api/cart/delete/<id>/ | Remove from cart |
| POST   | /api/orders/add/ | Place order |
| GET    | /api/orders/ | List orders |
| PUT    | /api/orders/update/<id>/ | Update order status |
| DELETE | /api/orders/delete/<id>/ | Delete order |
| GET    | /api/dashboard/stats/ | Dashboard statistics |

---

## Test Credentials

| Field    | Value |
|----------|-------|
| Email    | rahul@gmail.com |
| Password | rahul123 |

---

## Features

- Premium glassmorphism UI (Amazon + Flipkart + Apple inspired)
- Full CRUD for all 5 entities via Fetch API
- Product search, category filter, price filter, sort
- Wishlist (localStorage)
- Shopping cart with qty controls
- Checkout with 5 payment methods
- Order tracking timeline
- Customer dashboard with stats
- Admin dashboard with full management
- Toast notifications
- Loading skeletons
- Responsive mobile design
