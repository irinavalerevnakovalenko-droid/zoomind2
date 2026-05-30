from django.urls import path
from .consumers import WarehouseNotificationConsumer

websocket_urlpatterns = [
    path('ws/warehouse/', WarehouseNotificationConsumer.as_asgi()),
]