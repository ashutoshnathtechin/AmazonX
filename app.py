import os
import sqlite3
from functools import wraps

from flask import (
    Flask,
    flash,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "shopzone-dev-secret-key-change-in-production")
DATABASE = os.path.join(os.path.dirname(__file__), "shopzone.db")

PRODUCTS = [
    {
        "id": 1,
        "name": "Wireless Noise-Cancelling Headphones",
        "price": 149.99,
        "original_price": 199.99,
        "rating": 4.6,
        "reviews": 2847,
        "category": "Electronics",
        "badge": "Best Seller",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&h=400&fit=crop",
    },
    {
        "id": 2,
        "name": "Smart Watch Pro Series 8",
        "price": 299.00,
        "original_price": 399.00,
        "rating": 4.5,
        "reviews": 1923,
        "category": "Electronics",
        "badge": "Amazon's Choice",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop",
    },
    {
        "id": 3,
        "name": "Premium Leather Laptop Bag",
        "price": 79.99,
        "original_price": 99.99,
        "rating": 4.4,
        "reviews": 856,
        "category": "Fashion",
        "badge": "Limited Deal",
        "image": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop",
    },
    {
        "id": 4,
        "name": "4K Ultra HD Smart TV 55 inch",
        "price": 549.99,
        "original_price": 699.99,
        "rating": 4.7,
        "reviews": 3421,
        "category": "Electronics",
        "badge": "Best Seller",
        "image": "https://images.unsplash.com/photo-1593359673509-e743b3b8d1c3?w=400&h=400&fit=crop",
    },
    {
        "id": 5,
        "name": "Running Shoes - Ultra Comfort",
        "price": 89.99,
        "original_price": 129.99,
        "rating": 4.3,
        "reviews": 1567,
        "category": "Sports",
        "badge": "Deal of the Day",
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop",
    },
    {
        "id": 6,
        "name": "Stainless Steel Coffee Maker",
        "price": 59.99,
        "original_price": 79.99,
        "rating": 4.5,
        "reviews": 934,
        "category": "Home & Kitchen",
        "badge": "Amazon's Choice",
        "image": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e7?w=400&h=400&fit=crop",
    },
    {
        "id": 7,
        "name": "Professional DSLR Camera Kit",
        "price": 899.00,
        "original_price": 1099.00,
        "rating": 4.8,
        "reviews": 412,
        "category": "Electronics",
        "badge": "Premium",
        "image": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400&h=400&fit=crop",
    },
    {
        "id": 8,
        "name": "Organic Skincare Gift Set",
        "price": 45.99,
        "original_price": 65.99,
        "rating": 4.4,
        "reviews": 678,
        "category": "Beauty",
        "badge": "Trending",
        "image": "https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400&h=400&fit=crop",
    },
    {
        "id": 9,
        "name": "Gaming Mechanical Keyboard RGB",
        "price": 119.99,
        "original_price": 159.99,
        "rating": 4.6,
        "reviews": 2103,
        "category": "Electronics",
        "badge": "Best Seller",
        "image": "https://images.unsplash.com/photo-1511467687858-23d96c4e3224?w=400&h=400&fit=crop",
    },
    {
        "id": 10,
        "name": "Portable Bluetooth Speaker",
        "price": 39.99,
        "original_price": 59.99,
        "rating": 4.2,
        "reviews": 4521,
        "category": "Electronics",
        "badge": "Deal of the Day",
        "image": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400&h=400&fit=crop",
    },
    {
        "id": 11,
        "name": "Ergonomic Office Chair Pro",
        "price": 249.99,
        "original_price": 349.99,
        "rating": 4.5,
        "reviews": 789,
        "category": "Home & Kitchen",
        "badge": "Amazon's Choice",
        "image": "https://images.unsplash.com/photo-1580480057633-e03f8d64a574?w=400&h=400&fit=crop",
    },
    {
        "id": 12,
        "name": "Wireless Earbuds Pro",
        "price": 69.99,
        "original_price": 99.99,
        "rating": 4.4,
        "reviews": 5678,
        "category": "Electronics",
        "badge": "Best Seller",
        "image": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=400&h=400&fit=crop",
    },
]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_error):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.commit()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login", next=request.url))
        return view(*args, **kwargs)

    return wrapped


def get_product(product_id):
    return next((p for p in PRODUCTS if p["id"] == product_id), None)


def get_cart():
    return session.setdefault("cart", {})


def cart_count():
    cart = get_cart()
    return sum(item["qty"] for item in cart.values())


def cart_total():
    total = 0.0
    for product_id, item in get_cart().items():
        product = get_product(int(product_id))
        if product:
            total += product["price"] * item["qty"]
    return round(total, 2)


def get_cart_items():
    items = []
    for product_id, item in get_cart().items():
        product = get_product(int(product_id))
        if product:
            qty = item["qty"]
            items.append(
                {
                    **product,
                    "qty": qty,
                    "line_total": round(product["price"] * qty, 2),
                }
            )
    return items


@app.before_request
def before_request():
    if not hasattr(g, "db_initialized"):
        init_db()
        g.db_initialized = True


@app.context_processor
def inject_globals():
    return {
        "cart_count": cart_count(),
        "current_user": session.get("user_name"),
        "categories": sorted({p["category"] for p in PRODUCTS}),
    }


@app.route("/")
def index():
    category = request.args.get("category", "")
    search = request.args.get("search", "").strip().lower()
    products = PRODUCTS

    if category:
        products = [p for p in products if p["category"] == category]
    if search:
        products = [
            p
            for p in products
            if search in p["name"].lower() or search in p["category"].lower()
        ]

    return render_template(
        "index.html",
        products=products,
        active_category=category,
        search_query=search,
    )


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = get_product(product_id)
    if not product:
        flash("Product not found.", "error")
        return redirect(url_for("index"))
    related = [p for p in PRODUCTS if p["category"] == product["category"] and p["id"] != product_id][:4]
    return render_template("product.html", product=product, related=related)


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if session.get("user_id"):
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if not name or not email or not password:
            flash("All fields are required.", "error")
        elif password != confirm:
            flash("Passwords do not match.", "error")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "error")
        else:
            db = get_db()
            try:
                db.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, generate_password_hash(password)),
                )
                db.commit()
                flash("Account created successfully! Please log in.", "success")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("An account with this email already exists.", "error")

    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("index"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        db = get_db()
        user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            flash(f"Welcome back, {user['name']}!", "success")
            next_page = request.args.get("next") or url_for("index")
            return redirect(next_page)

        flash("Invalid email or password.", "error")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


@app.route("/cart")
def cart():
    items = get_cart_items()
    return render_template("cart.html", items=items, total=cart_total())


@app.route("/api/cart/add", methods=["POST"])
def add_to_cart():
    data = request.get_json(silent=True) or {}
    product_id = str(data.get("product_id", ""))
    qty = int(data.get("qty", 1))

    product = get_product(int(product_id)) if product_id.isdigit() else None
    if not product:
        return jsonify({"success": False, "message": "Product not found."}), 404

    cart = get_cart()
    current = cart.get(product_id, {"qty": 0})
    current["qty"] = min(current["qty"] + max(qty, 1), 10)
    cart[product_id] = current
    session.modified = True

    return jsonify(
        {
            "success": True,
            "message": f"{product['name']} added to cart.",
            "cart_count": cart_count(),
        }
    )


@app.route("/api/cart/update", methods=["POST"])
def update_cart():
    data = request.get_json(silent=True) or {}
    product_id = str(data.get("product_id", ""))
    qty = int(data.get("qty", 1))

    if product_id not in get_cart():
        return jsonify({"success": False, "message": "Item not in cart."}), 404

    if qty <= 0:
        get_cart().pop(product_id, None)
    else:
        get_cart()[product_id]["qty"] = min(qty, 10)

    session.modified = True
    return jsonify(
        {
            "success": True,
            "cart_count": cart_count(),
            "total": cart_total(),
        }
    )


@app.route("/api/cart/remove", methods=["POST"])
def remove_from_cart():
    data = request.get_json(silent=True) or {}
    product_id = str(data.get("product_id", ""))
    get_cart().pop(product_id, None)
    session.modified = True
    return jsonify({"success": True, "cart_count": cart_count(), "total": cart_total()})


@app.route("/buy-now/<int:product_id>")
@login_required
def buy_now(product_id):
    product = get_product(product_id)
    if not product:
        flash("Product not found.", "error")
        return redirect(url_for("index"))

    session["checkout_items"] = [{**product, "qty": 1, "line_total": product["price"]}]
    return redirect(url_for("checkout"))


@app.route("/checkout")
@login_required
def checkout():
    items = session.get("checkout_items") or get_cart_items()
    if not items:
        flash("Your cart is empty.", "warning")
        return redirect(url_for("index"))
    total = round(sum(item["line_total"] for item in items), 2)
    return render_template("checkout.html", items=items, total=total)


@app.route("/place-order", methods=["POST"])
@login_required
def place_order():
    items = session.get("checkout_items") or get_cart_items()
    if not items:
        flash("Nothing to order.", "warning")
        return redirect(url_for("index"))

    session.pop("checkout_items", None)
    session["cart"] = {}
    session.modified = True
    flash("Order placed successfully! Thank you for shopping with ShopZone.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True, port=5000)
