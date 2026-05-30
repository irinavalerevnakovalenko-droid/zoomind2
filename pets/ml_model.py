class NutritionRecommendationModel:
    def __init__(self):
        self.weights = {
            'same_species': 60,
            'universal_species': 25,
            'in_stock': 20,
            'good_stock': 10,
            'young_pet': 8,
            'senior_pet': 8,
            'normal_weight': 5,    
        }
        
    def score_product(self, pet, product):
        score = 0
        reasons = []
        
        if product.species == pet.species:
            score += self.weights['same_species']
            reasons.append('Подходит по виду питомца')
            
        if product.species == 'universal':
            score += self.weights['universal_species']
            reasons.append('Универсальный товар')
            
        if product.stock > 0:
            score += self.weights['in_stock']
            reasons.append('Есть в наличии')
            
        if product.stock >= 5:
            score += self.weights['good_stock']
            reasons.append('Хороший остаток')
            
        if pet.age <= 2:
            score += self.weights['young_pet']
            reasons.append('Подходит для молодого питомца')
            
        if pet.age >= 8:
            score += self.weights['senior_pet']
            reasons.append('Подходит для пожилого питомца')

        if 1 <= pet.weight <= 40:
            score += self.weights['normal_weight']
            reasons.append('Вес питомца в нормальном диапазоне')

        return score, reasons
    
nutrition_model = None
    
def load_nutrition_model():
    global nutrition_model
    nutrition_model = NutritionRecommendationModel()
    return nutrition_model
    
def get_nutrition_model():
    global nutrition_model
        
    if nutrition_model is None:
        nutrition_model = load_nutrition_model()
    return nutrition_model