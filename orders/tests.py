from django.test import override_settings
from rest_framework import status
from rest_framework.test import APITestCase

from products.models import Product
from users.models import CustomUser

@override_settings(
    CHANNEL_LAYERS={
        'default': {
            'BACKEND': 'channels.layers.InMemoryChannelLayer',
        },
    }
)
class OrderApiTest(APITestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        self.product = Product.objects.create(
            article='TEST-FOOD-1',
            name='Тестовый корм',
            category='food',
            species='cat',
            price='1000.00',
            stock=5,
            weight_kg='1.00'
        )
        
    def test_guest_cannot_create_order(self):
        response = self.client.post(
            '/api/orders/',
            {
                'items': [
                    {
                        'product': self.product.id,
                        'quantity': 1
                    }
                ]
            },
            format='json'
        )
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 5)
        
    def test_create_order_decreases_product_stock(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            '/api/orders/',
            {
                'items': [
                    {
                        'product': self.product.id,
                        'quantity': 2
                    }
                ]
            },
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 3)
    
    
        
    def test_cannot_order_more_than_available_stock(self):
        self.client.force_authenticate(user=self.user)
        
        response = self.client.post(
            '/api/orders/',
            {
                'items': [
                    {
                        'product': self.product.id,
                        'quantity': 10
                    }
                ]
            },
            format='json'
        )
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 5)
        
        