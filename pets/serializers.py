from rest_framework import serializers
from .models import Pet
from drf_spectacular.utils import extend_schema_field

class PetSerializer(serializers.ModelSerializer):
    species_display = serializers.CharField(
        source='get_species_display',
        read_only=True
    )
    
    breed_display = serializers.CharField(
        source='get_breed_display',
        read_only=True
    )
    owner_name = serializers.SerializerMethodField()
    
    @extend_schema_field(serializers.CharField())
    
    def get_owner_name(self, obj):
        return obj.owner.username
    
    class Meta:
        model = Pet
        fields = [
            'id',
            'name',
            'species',
            'species_display',
            'breed',
            'breed_display',
            'age',
            'weight',
            'owner',
            'owner_name',
            'created_at',
        ]
        read_only_fields = ['owner', 'created_at']
        
    def validate_weight(self, value):
        if value <= 0:
            raise serializers.ValidationError('Вес должен быть больше 0')
        if value > 200:
            raise serializers.ValidationError('Слишком большой вес')
        return value
    
    def validate_age(self, value):
        if value < 0:
            raise serializers.ValidationError('Возраст не может быть отрицательным')
        if value > 50:
            raise serializers.ValidationError('Укажите возраст в годах, не в месяцах.')
        return value
            