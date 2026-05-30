
from channels.generic.websocket import AsyncJsonWebsocketConsumer

class WarehouseNotificationConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.group_name = 'warehouse_notifications'
        
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        
        await self.accept()
        
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )
        
    async def order_created(self, event):
        await self.send_json({
            'type': 'order_created',
            'message': event['message'],
            'order_id': event['order_id'],
        })
        

