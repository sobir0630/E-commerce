from django_filters import rest_framework as django_filters
from product.models.models import Product

class ProductFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    category = django_filters.NumberFilter(field_name='category__id')
    
    class Meta:
        model = Product
        fields = ['category', 'min_price', 'max_price']