from django.db import models
from users.models import CustomUser
from django.utils import timezone


    
class Pet(models.Model):
    
    SPECIES_CHOICES = [
        ('cat', 'Кошка'),
        ('dog', 'Собака'),
        ('bird', 'Птица'),
        ('fish', 'Рыба'),
        ('other', 'Другое'),
    ]

    BREED_CHOICES = [
        ('persian', 'Персидская'),
        ('british', 'Британская'),
        ('maine_coon', 'Мейн-кун'),
        ('labrador', 'Лабрадор'),
        ('husky', 'Хаски'),
        ('poodle', 'Пудель'),
        ('mixed', 'Метис'),
        ('unknown', 'Неизвестно'),
    ]
    
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE,
                              related_name='pets',
                              verbose_name='Владелец'
                              )
    
    name = models.CharField(
        max_length=100, db_index=True, verbose_name='Имя питомца'
    )
    
    species = models.CharField(max_length=20, choices=SPECIES_CHOICES,
                               verbose_name='вид')
    
    breed = models.CharField(max_length=50, choices=BREED_CHOICES, verbose_name='Порода')
    
    age = models.PositiveBigIntegerField(verbose_name='Возраст(лет)')
    
    weight = models.DecimalField(max_digits=5, decimal_places=2, verbose_name='Вес')
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    recommendation_updated_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Рекомендации обновлены'
    )
    
    
    def save(self, *args, **kwargs):
        self.recommendation_updated_at = timezone.now()
        super().save(*args, **kwargs)
        
    
    
    class Meta:
        verbose_name = 'Питомец'
        verbose_name_plural = 'Питомцы'
        ordering = ['name']
        
    def __str__(self):
        return f'{self.name} ({self.get_species_display()})'
    
