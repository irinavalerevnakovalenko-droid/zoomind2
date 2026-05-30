from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    
    category_display = serializers.CharField(
        source='get_category_display',
        read_only=True
    )
    
    species_display = serializers.CharField(
        source='get_species_display',
        read_only=True
    )
    
    class Meta:
        model = Product
        fields = [
            'id',
            'article',
            'name',
            'category',
            'category_display',
            'species',
            'species_display',
            'price',
            'stock',
            'description',
            'image',
            'created_at',
            'weight_kg',
        ]
        
        read_only_fields = ['created_at']
        
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Цена должна быть больше 0')
        return value
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError('остаток не может быть отрицательным')
        return value
    
    