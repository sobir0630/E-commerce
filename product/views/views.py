from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status, filters
from rest_framework.decorators import action
from django_filters import rest_framework as django_filters
from rest_framework.permissions import IsAuthenticated
from drf_yasg.utils import swagger_auto_schema

from product.models.models import Category, Product
from product.serializers.serializer import ProductSerialzer, CategorySerializer
from product.filter import ProductFilter


class CategoryViews(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(tags=['Categories'])
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

class ProductViews(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerialzer
    
    filter_backends = (django_filters.DjangoFilterBackend, filters.SearchFilter)
    filterset_class = ProductFilter
    search_fields = ['name']
    
    @action(detail=True, methods=['get'])
    def related_posts(self, request, pk=None):
        product = self.get_object()
        related = Product.objects.filter(
            category=product.category,
            name=product.name,
        ).exclude(id=product.id)[:3]

        serializer = self.get_serializer(related, many=True)
        return Response(serializer.data)
    
    @swagger_auto_schema(tags=['Products'])
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
