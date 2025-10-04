from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from flask_session import Session
import bcrypt
import json
import os
from datetime import timedelta, datetime

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_USE_SIGNER'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=1)

Session(app)
CORS(app, supports_credentials=True, origins=['http://localhost:5000', 'http://127.0.0.1:5000', f'https://{os.environ.get("REPL_ID", "localhost")}.{os.environ.get("REPL_OWNER", "replit")}.repl.co'])

# Sample product data
PRODUCTS = [
    {
        "id": 1,
        "name": "Nike Air Max Flower Design",
        "description": "Flower Design Nike shoes with premium comfort",
        "price": 45.00,
        "image": "static/images/shoes1.png"
    },
    {
        "id": 2,
        "name": "Nike Air Max Fancy Design",
        "description": "Fancy Design Nike shoes for everyday wear",
        "price": 45.00,
        "image": "static/images/shoes3.png"
    },
    {
        "id": 3,
        "name": "Nike Air Max Chill Design",
        "description": "Chill Design Nike shoes for relaxed style",
        "price": 45.00,
        "image": "static/images/shoes4.png"
    },
    {
        "id": 4,
        "name": "Nike Air Max Sport",
        "description": "Premium Nike shoes for active lifestyle",
        "price": 45.00,
        "image": "static/images/shoe5.png"
    },
    {
        "id": 5,
        "name": "Nike Air Max Classic",
        "description": "Classic Nike design with modern comfort",
        "price": 45.00,
        "image": "static/images/shoes7.png"
    },
    {
        "id": 6,
        "name": "Nike Air Max Urban",
        "description": "Urban style Nike shoes for city life",
        "price": 45.00,
        "image": "static/images/shoes8.png"
    },
    {
        "id": 7,
        "name": "Nike Air Max Elite",
        "description": "Elite Nike shoes for performance",
        "price": 45.00,
        "image": "static/images/shoes9.png"
    },
    {
        "id": 8,
        "name": "Nike Air Max Pro",
        "description": "Professional Nike shoes for work and play",
        "price": 45.00,
        "image":"static/images/shoes10.png"
    },
    {
        "id": 9,
        "name": " Cherry Bloosom ",
        "description": "Chasing Sunsets.",
        "price": 45.00,
        "image":"static/images/p4.jpg"
    },
    {
        "id": 10,
        "name": "Mast & Harbour Men's Classic Floral Printed Casual Shirt",
        "description": "Chasing Sunsets.",
        "price": 45.00,
        "image":"static/images/p5.jpg"
    },
    {
        "id": 11,
        "name": "HERE&NOW Men's Original Floral Printed Oversized Casual Shirt",
        "description": "Stay Wild, Stay Free.",
        "price": 45.00,
        "image":"static/images/p6.jpg"
    },
    {
        "id": 12,
        "name": "Chemistry Women's Floral Printed Spread Collar Casual Shirt",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/p7.jpg"
    },
    {
        "id": 13,
        "name": "Chemistry Women's  Casual Shirt",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/p8.jpg"
    },
    {
        "id": 14,
        "name": "Chemistry Women's  Black Casual Shirt",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/p9.jpg"
    },
    {
        "id": 15,
        "name": "Mercury Cream and White Ditsy Printed Super Soft Premium Cotton Designer Shirt",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/p9.jpg"
    },
    {
        "id": 16,
        "name": "TAGAS women's Regular Jacket Fit",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/product_1.png"
    },
    {
        "id": 17,
        "name": "Mercury Red Ditsy Printed Super Soft Premium Cotton Designer Shir",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/product_10.png"
    },
    {
        "id": 18,
        "name": "Chemistry Women's Voilate Casual Shirt",
        "description": "Good Vibes Only",
        "price": 45.00,
        "image":"static/images/product_12.png"
    },
]

# In-memory storage (in production, use a proper database)
users_db = {
    "user@example.com": {
        "password": bcrypt.hashpw("password".encode('utf-8'), bcrypt.gensalt()),
        "name": "Test User"
    }
}

contact_messages = []
orders_db = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/products')
def get_products():
    """Get all products"""
    return jsonify(PRODUCTS)

@app.route('/api/user')
def get_user():
    """Check user authentication status"""
    if 'user_email' in session:
        return jsonify({
            'authenticated': True,
            'email': session['user_email'],
            'name': session.get('user_name', 'User')
        })
    return jsonify({'authenticated': False})

@app.route('/api/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'success': False, 'message': 'Email and password required'})
        
        # Check if user exists
        if email in users_db:
            stored_password = users_db[email]['password']
            if bcrypt.checkpw(password.encode('utf-8'), stored_password):
                session['user_email'] = email
                session['user_name'] = users_db[email]['name']
                session.permanent = True
                return jsonify({'success': True, 'message': 'Login successful'})
        
        return jsonify({'success': False, 'message': 'Invalid credentials'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': 'Login failed'})

@app.route('/api/logout')
def logout():
    """User logout endpoint"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/cart')
def get_cart():
    """Get cart items"""
    cart = session.get('cart', [])
    cart_items = []
    
    for item in cart:
        # Find product details
        product = next((p for p in PRODUCTS if p['id'] == item['product_id']), None)
        if product:
            cart_items.append({
                'id': item['product_id'],
                'name': product['name'],
                'price': product['price'],
                'quantity': item['quantity']
            })
    
    return jsonify(cart_items)

@app.route('/api/add_to_cart', methods=['POST'])
def add_to_cart():
    """Add item to cart"""
    try:
        data = request.get_json()
        product_id = data.get('product_id')
        
        if not product_id:
            return jsonify({'success': False, 'message': 'Product ID required'})
        
        # Validate product exists
        product = next((p for p in PRODUCTS if p['id'] == product_id), None)
        if not product:
            return jsonify({'success': False, 'message': 'Product not found'})
        
        # Initialize cart if it doesn't exist
        if 'cart' not in session:
            session['cart'] = []
        
        cart = session['cart']
        
        # Check if item already in cart
        existing_item = next((item for item in cart if item['product_id'] == product_id), None)
        
        if existing_item:
            existing_item['quantity'] += 1
        else:
            cart.append({'product_id': product_id, 'quantity': 1})
        
        session['cart'] = cart
        session.modified = True
        
        total_items = sum(item['quantity'] for item in cart)
        return jsonify({
            'success': True,
            'message': 'Product added to cart',
            'cart_count': total_items,
            'unique_items': len(cart)
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': 'Failed to add to cart'})

@app.route('/api/update_cart', methods=['POST'])
def update_cart():
    """Update cart item quantity"""
    try:
        data = request.get_json()
        product_id = data.get('product_id')
        quantity = data.get('quantity', 1)
        
        if not product_id:
            return jsonify({'success': False, 'message': 'Product ID required'})
        
        cart = session.get('cart', [])
        
        if quantity <= 0:
            # Remove item from cart
            cart = [item for item in cart if item['product_id'] != product_id]
        else:
            # Update quantity
            item = next((item for item in cart if item['product_id'] == product_id), None)
            if item:
                item['quantity'] = quantity
            else:
                cart.append({'product_id': product_id, 'quantity': quantity})
        
        session['cart'] = cart
        session.modified = True
        
        return jsonify({'success': True, 'message': 'Cart updated'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': 'Failed to update cart'})

@app.route('/api/contact', methods=['POST'])
def contact():
    """Handle contact form submission"""
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')
        
        if not all([name, email, message]):
            return jsonify({'success': False, 'message': 'All fields are required'})
        
        # Store contact message
        contact_messages.append({
            'name': name,
            'email': email,
            'message': message,
            'timestamp': None
        })
        
        return jsonify({'success': True, 'message': 'Message sent successfully'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': 'Failed to send message'})

@app.route('/api/checkout', methods=['POST'])
def checkout():
    """Handle checkout process"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['email', 'firstName', 'lastName', 'address', 'city', 'state', 'zip']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'success': False, 'message': f'{field} is required'})
        
        # Get cart items
        cart = session.get('cart', [])
        if not cart:
            return jsonify({'success': False, 'message': 'Cart is empty'})
        
        # Calculate total
        total = 0
        order_items = []
        for item in cart:
            product = next((p for p in PRODUCTS if p['id'] == item['product_id']), None)
            if product:
                item_total = product['price'] * item['quantity']
                total += item_total
                order_items.append({
                    'product_id': item['product_id'],
                    'name': product['name'],
                    'price': product['price'],
                    'quantity': item['quantity'],
                    'total': item_total
                })
        
        # Add shipping and tax
        shipping = 9.99
        tax = total * 0.08
        final_total = total + shipping + tax
        
        # Create order
        order = {
            'order_id': len(orders_db) + 1000,
            'customer': {
                'email': data['email'],
                'name': f"{data['firstName']} {data['lastName']}",
                'address': {
                    'street': data['address'],
                    'city': data['city'],
                    'state': data['state'],
                    'zip': data['zip']
                }
            },
            'items': order_items,
            'subtotal': total,
            'shipping': shipping,
            'tax': tax,
            'total': final_total,
            'payment_method': data.get('paymentMethod', 'card'),
            'status': 'confirmed',
            'timestamp': datetime.now().isoformat()
        }
        
        # Store order
        orders_db.append(order)
        
        # Clear cart
        session['cart'] = []
        session.modified = True
        
        return jsonify({
            'success': True,
            'message': 'Order placed successfully',
            'order_id': order['order_id'],
            'total': final_total
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': 'Checkout failed'})

# Add cache control headers
@app.after_request
def after_request(response):
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)