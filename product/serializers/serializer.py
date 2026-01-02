from rest_framework import serializers
from product.models.models import Category, Product

        
class ProductSerialzer(serializers.ModelSerializer):
    # category = serializers.StringRelatedField()
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'discription', 'slug', 'price', 'category']
        
class CategorySerializer(serializers.ModelSerializer):
    products = ProductSerialzer(many=True, read_only=True)  # related_name ishlaydi
    
    class Meta:
        model = Category
        fields = "__all__"