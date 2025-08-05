# This script preloads 4 products into the database
from app import db
from app.models import Product

def preload_products():
    products = [
        Product(name='Product 1', price=100, description='First product'),
        Product(name='Product 2', price=200, description='Second product'),
        Product(name='Product 3', price=300, description='Third product'),
        Product(name='Product 4', price=400, description='Fourth product'),
    ]
    db.session.add_all(products)
    db.session.commit()
    print('Products preloaded.')

if __name__ == "__main__":
    preload_products()
