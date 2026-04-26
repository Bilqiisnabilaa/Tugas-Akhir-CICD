"""
Unit tests for E-Commerce Application
"""

import pytest
import json
from src.app import app


@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestHealthCheck:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check returns 200"""
        response = client.get('/health')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert data['service'] == 'ecommerce-service'


class TestProducts:
    """Test product endpoints"""
    
    def test_get_all_products(self, client):
        """Test getting all products"""
        response = client.get('/api/v1/products')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert 'data' in data
        assert 'count' in data
    
    def test_get_product_by_id(self, client):
        """Test getting product by ID"""
        response = client.get('/api/v1/products/1')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['data']['id'] == 1
    
    def test_get_nonexistent_product(self, client):
        """Test getting non-existent product"""
        response = client.get('/api/v1/products/9999')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['status'] == 'error'
    
    def test_create_product(self, client):
        """Test creating new product"""
        new_product = {
            'name': 'Test Product',
            'price': 99.99,
            'stock': 5
        }
        response = client.post('/api/v1/products',
                              data=json.dumps(new_product),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['data']['name'] == 'Test Product'
    
    def test_create_product_missing_fields(self, client):
        """Test creating product with missing fields"""
        invalid_product = {
            'name': 'Test Product'
            # Missing price
        }
        response = client.post('/api/v1/products',
                              data=json.dumps(invalid_product),
                              content_type='application/json')
        assert response.status_code == 400
        data = json.loads(response.data)
        assert data['status'] == 'error'
    
    def test_update_product(self, client):
        """Test updating product"""
        update_data = {
            'name': 'Updated Laptop',
            'price': 1199.99
        }
        response = client.put('/api/v1/products/1',
                             data=json.dumps(update_data),
                             content_type='application/json')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['data']['name'] == 'Updated Laptop'
    
    def test_delete_product(self, client):
        """Test deleting product"""
        # Create a product first
        new_product = {
            'name': 'To Delete',
            'price': 50.00,
            'stock': 1
        }
        create_response = client.post('/api/v1/products',
                                     data=json.dumps(new_product),
                                     content_type='application/json')
        product_id = json.loads(create_response.data)['data']['id']
        
        # Delete it
        delete_response = client.delete(f'/api/v1/products/{product_id}')
        assert delete_response.status_code == 200
        
        # Verify it's deleted
        get_response = client.get(f'/api/v1/products/{product_id}')
        assert get_response.status_code == 404


class TestOrders:
    """Test order endpoints"""
    
    def test_get_all_orders(self, client):
        """Test getting all orders"""
        response = client.get('/api/v1/orders')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert 'data' in data
    
    def test_create_order(self, client):
        """Test creating new order"""
        order_data = {
            'product_id': 1,
            'quantity': 2
        }
        response = client.post('/api/v1/orders',
                              data=json.dumps(order_data),
                              content_type='application/json')
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert data['data']['quantity'] == 2
    
    def test_create_order_missing_fields(self, client):
        """Test creating order with missing fields"""
        invalid_order = {
            'product_id': 1
            # Missing quantity
        }
        response = client.post('/api/v1/orders',
                              data=json.dumps(invalid_order),
                              content_type='application/json')
        assert response.status_code == 400
    
    def test_create_order_invalid_product(self, client):
        """Test creating order for non-existent product"""
        order_data = {
            'product_id': 9999,
            'quantity': 1
        }
        response = client.post('/api/v1/orders',
                              data=json.dumps(order_data),
                              content_type='application/json')
        assert response.status_code == 404


class TestStatistics:
    """Test statistics endpoint"""
    
    def test_get_stats(self, client):
        """Test getting application statistics"""
        response = client.get('/api/v1/stats')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
        assert 'total_products' in data['data']
        assert 'total_orders' in data['data']
        assert 'total_revenue' in data['data']


class TestErrorHandling:
    """Test error handling"""
    
    def test_404_error(self, client):
        """Test 404 error handling"""
        response = client.get('/api/v1/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert data['status'] == 'error'


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
