from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Order

@receiver(post_save, sender=Order)
def send_order_created_notification(sender, instance, created, **kwargs):
    if not created:
        return
    
    channel_layer = get_channel_layer()
    
    async_to_sync(channel_layer.group_send)(
        'warehouse_notifications',
        {
            'type': 'order_created',
            'message': f'Создан новый заказ #{instance.id}',
            'order_id': instance.id,
        }
    )    
    