# Task 1: Simple E-commerce Store

A beginner-friendly e-commerce website built with **Django**, **HTML**, **CSS**, **JavaScript**, and **SQLite**.

## Features (Task 1 Requirements)

| Feature | URL |
|---------|-----|
| Product Listing Page | `/` |
| Product Details Page | `/product/<id>/` |
| User Registration | `/accounts/register/` |
| User Login | `/accounts/login/` |
| Shopping Cart | `/cart/` |
| Order Processing (Checkout) | `/orders/checkout/` |
| Order Confirmation | `/orders/confirmation/<order_number>/` |

## Database (SQLite)

Stores three main types of data:

- **Users** — Django built-in `User` model (registration/login)
- **Products** — `shop.Product` model
- **Orders** — `orders.Order` and `orders.OrderItem` models

## Project Structure

```
ecommerce/
├── manage.py
├── requirements.txt
├── ecommerce/          # Project settings
├── accounts/           # Registration & login
├── shop/               # Product listing & details
├── cart/               # Shopping cart
├── orders/             # Checkout & order processing
├── templates/          # HTML templates
└── static/
    ├── css/style.css   # Plain CSS styling
    └── js/main.js      # Simple JavaScript
```

## How to Run

```powershell
cd c:\Users\antra\OneDrive\Documents\ecommerce

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

## Default Admin Account

After running `seed_data`:

- **Username:** admin
- **Password:** admin123

Use `/admin/` to manage products and orders.

## User Flow

1. Browse products on the listing page
2. View product details
3. Register or login
4. Add products to cart
5. Go to checkout and fill delivery details
6. Place order and see confirmation page
