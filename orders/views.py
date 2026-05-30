from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Order, OrderItem
from products.models import Product
from .serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Order.objects.none()
    
    def get_queryset(self):
        return Order.objects.filter(
            customer=self.request.user
        ).select_related(
            'customer'
        ).prefetch_related('orderitem_set__product')
        
    def create(self, request, *args, **kwargs):
        items_data = request.data.get('items', [])
        
        if not items_data:
            return Response(
                {'error': 'Добавьте хотя бы один товар.'},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        for item in items_data:
            try:
                product = Product.objects.get(id=item['product'])
            except Product.DoesNotExist:
                return Response(
                    {'error': f'Товар с id {item["product"]} не найден'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if product.stock < item['quantity']:
                return Response(
                    {'error': f'Недостаточно товара "{product.name}". '
                     f'Доступно: {product.stock} шт'},
                    status=status.HTTP_400_BAD_REQUEST
                )
                
        order = Order.objects.create(customer=request.user)
        
        for item in items_data:
            product = Product.objects.get(id=item['product'])
            quantity = item['quantity']
            
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity
            )
            
            product.stock -= quantity
            product.save()
         
        serializer = self.get_serializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    