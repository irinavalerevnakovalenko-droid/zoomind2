from products.models import Product
from .ml_model import get_nutrition_model
from django.core.cache import cache


class FoodRecommendationService:
    
    def recommend_for_pet(self, pet):
        cache_key = f'food_recommendations_pet_{pet.id}_{pet.recommendation_updated_at}'
        cached_recommendation = cache.get(cache_key)
        
        if cached_recommendation:
            return cached_recommendation 
        model = get_nutrition_model()
        
        products = Product.objects.filter(
            category='food',
            stock__gt=0,
            species__in=[pet.species, 'universal']
        )
        
        recommendations = []
        for product in products:
            score, reasons = model.score_product(pet, product)
            recommendations.append({
                    'id': product.id,
                    'name': product.name,
                    'article': product.article,
                    'price': product.price,
                    'stock': product.stock,
                    'score': score,
                    'reasons': reasons,
                })
        
        recommendations = sorted(
            recommendations,
            key=lambda item: item['score'],
            reverse=True
        )[:5]
        
        result = {
            'pet': pet.name,
            'species': pet.get_species_display(),
            'age': pet.age,
            'weight': pet.weight,
            'recommendations': recommendations,
        }
        
        cache.set(cache_key, result, 60 * 15)
        return result

        
        
food_recommendation_service = FoodRecommendationService()