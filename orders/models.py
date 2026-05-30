from django.db import models
from users.models import CustomUser
from products.models import Product

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('processing', 'В обработке'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменён'),
    ]
    
    customer = models.ForeignKey(CustomUser,
                                 on_delete=models.CASCADE,
                                 related_name='orders',
                                 verbose_name='Покупатель')
    
    products = models.ManyToManyField(Product, through='OrderItem',
                                      verbose_name='Товары')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,
                              default='new', verbose_name='Статус')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']
        
    def __str__(self):
        return f'Заказ #{self.id} от {self.customer.username}'
    
    def get_total_price(self):
        total = sum(
            item.product.price * item.quantity
            for item in self.orderitem_set.all()
        )
        return total
    
class OrderItem(models.Model):
    order = models.ForeignKey('Order', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1, verbose_name='Количество')
        
    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказа'
            
    def __str__(self):
        return f'{self.product.name} * {self.quantity}'
        
        
