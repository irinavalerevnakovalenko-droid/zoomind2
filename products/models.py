from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Корм'),
        ('toy', 'Игрушка'),
        ('medicine', 'Лекарство'),
        ('accessory', 'Аксессуар'),
    ]
    
    SPECIES_CHOICES = [
        ('cat', 'Для кошек'),
        ('dog', 'Для собак'),
        ('bird', 'Для птиц'),
        ('universal', 'Универсальный'),
    ]

    article = models.CharField(max_length=50, unique=True, db_index=True, 
                               verbose_name='Артикул')
    
    name = models.CharField(max_length=200, verbose_name='Название')
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, 
                                verbose_name='Категория')
   
    species = models.CharField(max_length=50, choices=SPECIES_CHOICES, default='universal', 
                               verbose_name='Вид животного') 
    
    stock = models.PositiveIntegerField(default=0, 
                                        verbose_name='Остаток на складе')
    
    price = models.DecimalField(max_digits=10, decimal_places=2, 
                                verbose_name='Цена')
    
    description = models.TextField(blank=True, verbose_name='Описание')
    
    image = models.ImageField(upload_to='products/',
                              blank=True, null=True,
                              verbose_name='Изображение')
    
    weight_kg = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Вес упаковки, кг'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    
    
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
        
    def __str__(self):
        return f'{self.article} - {self.name}'
    