from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend, FilterSet
from django_filters import rest_framework as django_filters
from django.db.models import Q
from .models import Product
from .serializers import ProductSerializer
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page


class ProductFilter(FilterSet):
    min_price = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='gte'
    )
    
    max_price = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='lte'
    )
    
    category = django_filters.ChoiceFilter(
        choices=Product.CATEGORY_CHOICES
    )
    
    species = django_filters.ChoiceFilter(
        choices=Product.SPECIES_CHOICES
    )
    
    in_stock = django_filters.BooleanFilter(
        field_name='stock',
        method='filter_in_stock'
    )
    
    def filter_in_stock(self, queryset, name, value):
        if value:
            return queryset.filter(stock__gt=0)
        return queryset
    
    class Meta:
        model = Product
        fields = ['category', 'species', 'min_price', 'max_price', 'in_stock']

@method_decorator(cache_page(60 * 5), name='list')
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter
    
    filter_backends =[
        DjangoFilterBackend,
        filters.OrderingFilter
    ]
    
    ordering_fields = ['price', 'name', 'created_at', 'stock']
    ordering = ['-created_at']
    
    def get_queryset(self):
        queryset = Product.objects.all()
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(article__icontains=search) |
                Q(description__icontains=search)
                )
        return queryset
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]