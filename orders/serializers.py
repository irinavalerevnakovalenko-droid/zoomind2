from rest_framework import serializers
from .models import Order, OrderItem
from products.models import Product
from drf_spectacular.utils import extend_schema_field

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(
        source='product.name',
        read_only=True
    )
    
    product_price = serializers.DecimalField(
        source='product.price',
        max_digits=10,
        decimal_places=2,
        read_only=True
    )
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'product_price', 'quantity']
        
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(
        source='orderitem_set',
        many=True,
        read_only=True
    )
    
    total_price = serializers.SerializerMethodField()
    
    @extend_schema_field(serializers.DecimalField(max_digits=10, decimal_places=2))
    
    def get_total_price(self, obj):
        return obj.get_total_price()
    
    status_display = serializers.CharField(
        source='get_status_display',
        read_only=True
    )
    
    customer_name = serializers.CharField(
        source='customer.username',
        read_only=True    
    )
    
    class Meta:
        model = Order
        fields = [
            'id',
            'customer',
            'customer_name',
            'status',
            'status_display',
            'items',
            'total_price',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['customer', 'created_at', 'updated_at']
        
        
    
    
    
    