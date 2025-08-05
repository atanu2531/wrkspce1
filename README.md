# Shopping Cart Flask App

## Features
- User registration and storage
- 4 products (preloaded)
- Shopping cart functionality
- UPI transaction simulation
- Local PostgreSQL database

## Setup
1. Install PostgreSQL and create a database named `shopping_cart`.
2. Update the database URI in `app/__init__.py` if needed.
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Initialize the database:
   ```
   python
   >>> from app import db
   >>> db.create_all()
   >>> from app.models import Product
   >>> db.session.add_all([
           Product(name='Product 1', price=100, description='First product'),
           Product(name='Product 2', price=200, description='Second product'),
           Product(name='Product 3', price=300, description='Third product'),
           Product(name='Product 4', price=400, description='Fourth product')
       ])
   >>> db.session.commit()
   >>> exit()
   ```
5. Run the app:
   ```
   python run.py
   ```

## Endpoints
- `POST /register` - Register user
- `GET /products` - List products
- `POST /cart` - Add to cart
- `GET /cart/<user_id>` - View cart
- `POST /checkout` - Simulate UPI transaction
