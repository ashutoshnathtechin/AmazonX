# ShopZone — Amazon-Style E-Commerce Website

A full-featured online shopping website built with **HTML**, **CSS**, **JavaScript**, and **Python Flask**.

## Features

- Amazon-inspired modern UI/UX design
- User **Sign Up** and **Login** with secure password hashing
- **12 products** with images, prices, ratings, and badges
- **Add to Cart** and **Buy Now** functionality
- Shopping cart with quantity updates
- Secure checkout flow (login required)
- Category filtering and product search
- Responsive design for mobile, tablet, and desktop

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the app

```bash
python app.py
```

### 3. Open in browser

Visit **https://amazon-x-gamma.vercel.app/**

## Pages

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Product grid with deals banner |
| Login | `/login` | Sign in to your account |
| Sign Up | `/signup` | Create a new account |
| Product Detail | `/product/<id>` | Individual product page |
| Cart | `/cart` | Shopping cart |
| Checkout | `/checkout` | Place order (login required) |

## Project Structure

```
yoyo/
├── app.py              # Flask backend (routes, auth, cart)
├── requirements.txt    # Python dependencies
├── shopzone.db         # SQLite database (auto-created)
├── static/
│   ├── css/style.css   # Amazon-style styling
│   └── js/main.js      # Cart & UI interactions
└── templates/
    ├── base.html       # Layout with header/footer
    ├── index.html      # Home page
    ├── login.html      # Login page
    ├── signup.html     # Sign up page
    ├── product.html    # Product detail
    ├── cart.html       # Shopping cart
    └── checkout.html   # Checkout page
```

## Usage Tips

1. **Browse products** on the home page
2. **Create an account** via Sign Up (top nav or header)
3. Click **Add to Cart** to collect items, or **Buy Now** for instant checkout
4. View your cart via the cart icon in the header
5. **Buy Now** and **Checkout** require you to be logged in
