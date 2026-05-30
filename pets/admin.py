from django.contrib import admin
from .models import Pet


    

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'species', 'breed', 'age', 'weight', 'owner']
    list_filter = ['species', 'breed']
    search_fields = ['name', 'owner__username']
    ordering = ['name']
    
    