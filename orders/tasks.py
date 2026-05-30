from datetime import timedelta
from celery import shared_task
from django.utils import timezone
from .models import Order

@shared_task
def send_order_reminder(order_id):
    return f'Напоминание по заказу #{order_id} отправлено'

@shared_task
def send_order_reminders():
    reminder_date = timezone.now() - timedelta(days=30)
    
    orders = Order.objects.filter(
        created_at__date=reminder_date.date()
    ).select_related('customer').prefetch_related('orderitem_set__product')
    
    reminders = []
    
    for order in orders:
        product_names = [
            item.product.name
            for item in order.orderitem_set.all()
        ]
        
        reminders.append({
            'order_id': order.id,
            'customer': order.customer.username,
            'email': order.customer.email,
            'products': product_names,
            'message': f'Пора повторить покупку по заказу #{order.id}',
        })
    
    return {
        'checked_date': reminder_date.date().isoformat(),
        'count': len(reminders),
        'reminders': reminders,
    }
    

@shared_task
def check_customer_food_supply():
    today = timezone.now().date()
    warnings = []
    
    orders = Order.objects.filter(
        orderitem__product__category='food'
    ).select_related('customer').prefetch_related(
        'orderitem_set__product'
    ).distinct()
    
    for order in orders:
        total_food_weight = 0
        food_items = []
        
        for item in order.orderitem_set.all():
            product = item.product
            
            if product.category != 'food':
                continue
            if product.species != 'cat':
                continue
            if not product.weight_kg:
                continue
            
            total_food_weight += product.weight_kg * item.quantity
            food_items.append(product.name)
            
        if total_food_weight <= 0:
            continue
        
        days_supply = int(total_food_weight * 30)
        food_ends_at = order.created_at.date() + timedelta(days=days_supply)
        remind_at = food_ends_at - timedelta(days=10)
        
        if remind_at <= today:
            warnings.append({
               'order_id': order.id,
                'customer': order.customer.username,
                'email': order.customer.email,
                'food_items': food_items,
                'total_food_weight_kg': float(total_food_weight),
                'days_supply': days_supply,
                'remind_at': remind_at.isoformat(),
                'message': f'У клиента может закончиться корм по заказу #{order.id} через 10 дней',
            })
            
    return {
        'checked_at': today.isoformat(),
        'count': len(warnings),
        'warnings': warnings,
    }


