from app import app, db
from app.models import User, Product, CartItem, Transaction
from flask import request, jsonify

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    if not all(k in data for k in ("username", "email", "password")):
        return jsonify({"error": "Missing fields"}), 400
    if User.query.filter((User.username == data["username"]) | (User.email == data["email"])).first():
        return jsonify({"error": "User already exists"}), 400
    user = User(username=data["username"], email=data["email"], password=data["password"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User registered successfully"})

@app.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    return jsonify([{ "id": p.id, "name": p.name, "price": p.price, "description": p.description } for p in products])

@app.route("/cart", methods=["POST"])
def add_to_cart():
    data = request.json
    user_id = data.get("user_id")
    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)
    if not (user_id and product_id):
        return jsonify({"error": "Missing user_id or product_id"}), 400
    cart_item = CartItem.query.filter_by(user_id=user_id, product_id=product_id).first()
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
        db.session.add(cart_item)
    db.session.commit()
    return jsonify({"message": "Added to cart"})

@app.route("/cart/<int:user_id>", methods=["GET"])
def get_cart(user_id):
    items = CartItem.query.filter_by(user_id=user_id).all()
    result = []
    for item in items:
        product = Product.query.get(item.product_id)
        result.append({
            "product_id": product.id,
            "name": product.name,
            "price": product.price,
            "quantity": item.quantity
        })
    return jsonify(result)

@app.route("/checkout", methods=["POST"])
def checkout():
    data = request.json
    user_id = data.get("user_id")
    upi_id = data.get("upi_id")
    if not (user_id and upi_id):
        return jsonify({"error": "Missing user_id or upi_id"}), 400
    items = CartItem.query.filter_by(user_id=user_id).all()
    if not items:
        return jsonify({"error": "Cart is empty"}), 400
    total = sum(Product.query.get(item.product_id).price * item.quantity for item in items)
    txn = Transaction(user_id=user_id, amount=total, upi_id=upi_id, status="success")
    db.session.add(txn)
    CartItem.query.filter_by(user_id=user_id).delete()
    db.session.commit()
    return jsonify({"message": "Transaction successful", "amount": total})
