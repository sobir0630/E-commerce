from django.contrib import admin
from product.models.models import Category, Product


# Register your models here.
@admin.register(Category)
class Categories(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_filter = ('name',)
    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')
    search_fields = ('name',)
    list_filter = ('price',)