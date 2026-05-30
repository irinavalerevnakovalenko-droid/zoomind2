from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Pet
from .serializers import PetSerializer
from .services import food_recommendation_service

class PetViewSet(viewsets.ModelViewSet):
    serializer_class = PetSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Pet.objects.none()
    
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    
    filterset_fields = ['species', 'breed']
    search_fields = ['name']
    ordering_fields = ['name', 'age', 'weight']
    ordering = ['name']
    
    def get_queryset(self):
        return Pet.objects.filter(
            owner=self.request.user    
        ).select_related('owner')
        
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        
    @action(detail=True, methods=['get'], url_path='recommend-food')
    def recommend_food(self, request, pk=None):
    
        pet = self.get_object()
        recommendation = food_recommendation_service.recommend_for_pet(pet)
        return Response(recommendation)
    
    
    
    
    
