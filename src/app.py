"""
Main Flask Application for E-Commerce Microservice
"""

from flask import Flask, jsonify, request
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Sample data storage
products = {
    1: {'id': 1, 'name': 'Laptop', 'price': 999.99, 'stock': 10},
    2: {'id': 2, 'name': 'Mouse', 'price': 29.99, 'stock': 50},
    3: {'id': 3, 'name': 'Keyboard', 'price': 79.99, 'stock': 30},
}

orders = {}
order_counter = 1


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    logger.info("Health check endpoint called")
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'ecommerce-service',
        'version': '1.0.0'
    }), 200


@app.route('/api/v1/products', methods=['GET'])
def get_products():
    """Get all products"""
    logger.info("Fetching all products")
    return jsonify({
        'status': 'success',
        'data': list(products.values()),
        'count': len(products)
    }), 200


@app.route('/api/v1/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get specific product by ID"""
    logger.info(f"Fetching product with ID: {product_id}")
    if product_id not in products:
        logger.warning(f"Product not found: {product_id}")
        return jsonify({
            'status': 'error',
            'message': f'Product {product_id} not found'
        }), 404
    
    return jsonify({
        'status': 'success',
        'data': products[product_id]
    }), 200


@app.route('/api/v1/products', methods=['POST'])
def create_product():
    """Create new product"""
    data = request.get_json()
    
    if not data or 'name' not in data or 'price' not in data:
        logger.error("Invalid product data")
        return jsonify({
            'status': 'error',
            'message': 'Missing required fields: name, price'
        }), 400
    
    product_id = max(products.keys()) + 1 if products else 1
    new_product = {
        'id': product_id,
        'name': data['name'],
        'price': data['price'],
        'stock': data.get('stock', 0)
    }
    
    products[product_id] = new_product
    logger.info(f"Product created: {product_id}")
    
    return jsonify({
        'status': 'success',
        'data': new_product,
        'message': 'Product created successfully'
    }), 201


@app.route('/api/v1/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """Update product"""
    if product_id not in products:
        logger.warning(f"Product not found for update: {product_id}")
        return jsonify({
            'status': 'error',
            'message': f'Product {product_id} not found'
        }), 404
    
    data = request.get_json()
    product = products[product_id]
    
    if 'name' in data:
        product['name'] = data['name']
    if 'price' in data:
        product['price'] = data['price']
    if 'stock' in data:
        product['stock'] = data['stock']
    
    logger.info(f"Product updated: {product_id}")
    return jsonify({
        'status': 'success',
        'data': product,
        'message': 'Product updated successfully'
    }), 200


@app.route('/api/v1/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Delete product"""
    if product_id not in products:
        logger.warning(f"Product not found for deletion: {product_id}")
        return jsonify({
            'status': 'error',
            'message': f'Product {product_id} not found'
        }), 404
    
    deleted = products.pop(product_id)
    logger.info(f"Product deleted: {product_id}")
    
    return jsonify({
        'status': 'success',
        'data': deleted,
        'message': 'Product deleted successfully'
    }), 200


@app.route('/api/v1/orders', methods=['GET'])
def get_orders():
    """Get all orders"""
    logger.info("Fetching all orders")
    return jsonify({
        'status': 'success',
        'data': list(orders.values()),
        'count': len(orders)
    }), 200


@app.route('/api/v1/orders', methods=['POST'])
def create_order():
    """Create new order"""
    global order_counter
    
    data = request.get_json()
    
    if not data or 'product_id' not in data or 'quantity' not in data:
        logger.error("Invalid order data")
        return jsonify({
            'status': 'error',
            'message': 'Missing required fields: product_id, quantity'
        }), 400
    
    product_id = data['product_id']
    quantity = data['quantity']
    
    if product_id not in products:
        logger.warning(f"Product not found for order: {product_id}")
        return jsonify({
            'status': 'error',
            'message': f'Product {product_id} not found'
        }), 404
    
    product = products[product_id]
    if product['stock'] < quantity:
        logger.warning(f"Insufficient stock for product: {product_id}")
        return jsonify({
            'status': 'error',
            'message': 'Insufficient stock'
        }), 400
    
    order_id = order_counter
    order_counter += 1
    
    new_order = {
        'id': order_id,
        'product_id': product_id,
        'product_name': product['name'],
        'quantity': quantity,
        'unit_price': product['price'],
        'total_price': product['price'] * quantity,
        'status': 'pending',
        'created_at': datetime.now().isoformat()
    }
    
    orders[order_id] = new_order
    product['stock'] -= quantity
    
    logger.info(f"Order created: {order_id}")
    
    return jsonify({
        'status': 'success',
        'data': new_order,
        'message': 'Order created successfully'
    }), 201


@app.route('/api/v1/stats', methods=['GET'])
def get_stats():
    """Get application statistics"""
    logger.info("Fetching application statistics")
    
    total_products = len(products)
    total_orders = len(orders)
    total_revenue = sum(order['total_price'] for order in orders.values())
    
    return jsonify({
        'status': 'success',
        'data': {
            'total_products': total_products,
            'total_orders': total_orders,
            'total_revenue': total_revenue,
            'timestamp': datetime.now().isoformat()
        }
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    logger.warning(f"404 error: {error}")
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"500 error: {error}")
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500


if __name__ == '__main__':
    logger.info("Starting E-Commerce Application")
    app.run(host='0.0.0.0', port=5000, debug=False)
