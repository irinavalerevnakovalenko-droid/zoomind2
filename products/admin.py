from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['article', 'name', 'category', 'price', 'weight_kg', 'stock']
    list_filter = ['category', 'species']
    search_fields = ['article', 'name']
    ordering = ['name']
    list_editable = ['price', 'stock']
    
    
    
    