from django.apps import AppConfig


class PetsConfig(AppConfig):
    name = 'pets'
    
    def ready(self):
        from .ml_model import load_nutrition_model
        load_nutrition_model()
