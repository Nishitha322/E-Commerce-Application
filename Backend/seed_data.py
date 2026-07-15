"""
Seed script — run once: python3 seed_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from shop.models import Customer, Category, Product, Cart, Order  # noqa: E402

# ---- Categories ----
cats = [
    ('Electronics', 'Mobiles, Laptops, Accessories, Televisions'),
    ('Fashion', 'Men and Women clothing, Footwear, Accessories'),
    ('Home & Kitchen', 'Furniture, Cookware, Home Decor'),
    ('Sports', 'Fitness equipment, Sports accessories'),
    ('Books', 'Fiction, Non-Fiction, Academic, Comics'),
]
cat_map = {}
for name, desc in cats:
    obj, _ = Category.objects.get_or_create(category_name=name, defaults={'description': desc})
    cat_map[name] = obj
    print(f"  Category: {name}")

# ---- Customers ----
customers = [
    ('Rahul Sharma', 'rahul@gmail.com', '9876543210', 'Hyderabad', 'rahul123'),
    ('Priya Patel', 'priya@gmail.com', '9876500001', 'Mumbai', 'priya123'),
    ('Amit Kumar', 'amit@gmail.com', '9876500002', 'Delhi', 'amit123'),
    ('Sneha Reddy', 'sneha@gmail.com', '9876500003', 'Bangalore', 'sneha123'),
]
for full_name, email, phone, address, password in customers:
    obj, created = Customer.objects.get_or_create(email=email, defaults={
        'full_name': full_name, 'phone': phone, 'address': address, 'password': password,
    })
    print(f"  Customer: {full_name} {'(created)' if created else '(exists)'}")

# ---- Products ----
products = [
    ('Samsung Galaxy S25', 'Electronics', 'Samsung', 79999, 50,
     'https://images.pexels.com/photos/404280/pexels-photo-404280.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Latest Samsung flagship with 200MP camera, Snapdragon 8 Gen 4, 5G', 4.7),
    ('Apple iPhone 16 Pro', 'Electronics', 'Apple', 134900, 30,
     'https://images.pexels.com/photos/788946/pexels-photo-788946.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Apple A18 Pro chip, ProRes video, Titanium design', 4.9),
    ('Sony WH-1000XM5 Headphones', 'Electronics', 'Sony', 29990, 100,
     'https://images.pexels.com/photos/3394650/pexels-photo-3394650.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Industry-leading noise cancellation, 30hr battery', 4.8),
    ('Dell XPS 15 Laptop', 'Electronics', 'Dell', 149990, 20,
     'https://images.pexels.com/photos/18105/pexels-photo.jpg?auto=compress&cs=tinysrgb&w=400',
     'Intel Core i9, 32GB RAM, 1TB SSD, OLED display', 4.6),
    ('Nike Air Max 270', 'Fashion', 'Nike', 12995, 200,
     'https://images.pexels.com/photos/2529148/pexels-photo-2529148.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Lightweight running shoe with Max Air cushioning', 4.5),
    ('Levi\'s 511 Slim Jeans', 'Fashion', 'Levi\'s', 3499, 150,
     'https://images.pexels.com/photos/1598507/pexels-photo-1598507.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Slim fit stretch denim, classic 5-pocket style', 4.4),
    ('Instant Pot Duo 7-in-1', 'Home & Kitchen', 'Instant Pot', 9999, 60,
     'https://images.pexels.com/photos/4259141/pexels-photo-4259141.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Pressure cooker, slow cooker, rice cooker, steamer, saute, yogurt', 4.7),
    ('Yoga Mat Premium', 'Sports', 'Adidas', 1999, 300,
     'https://images.pexels.com/photos/3822622/pexels-photo-3822622.jpeg?auto=compress&cs=tinysrgb&w=400',
     'Non-slip, 6mm thick eco-friendly TPE yoga mat', 4.6),
]
for prod in products:
    name, cat, brand, price, stock, img, desc, rating = prod
    obj, created = Product.objects.get_or_create(product_name=name, defaults={
        'category': cat, 'brand': brand, 'price': price, 'stock': stock,
        'image_url': img, 'description': desc, 'rating': rating,
    })
    print(f"  Product: {name} {'(created)' if created else '(exists)'}")

# ---- Cart ----
if not Cart.objects.filter(customer_name='Rahul Sharma', product_name='Samsung Galaxy S25').exists():
    Cart.objects.create(
        customer_name='Rahul Sharma',
        product_name='Samsung Galaxy S25',
        quantity=1,
        price=79999,
        total_price=79999,
    )
    print("  Cart: Rahul Sharma → Samsung Galaxy S25 (created)")

# ---- Orders ----
if not Order.objects.filter(customer_name='Rahul Sharma').exists():
    Order.objects.create(
        customer_name='Rahul Sharma',
        total_amount=79999,
        payment_method='UPI',
        payment_status='Paid',
        delivery_status='Processing',
    )
    print("  Order: Rahul Sharma → Samsung Galaxy S25 (created)")

print("\nSeed complete.")
