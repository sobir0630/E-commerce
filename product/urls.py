from django.urls import path
from rest_framework.routers import DefaultRouter
from product.views.views import CategoryViews, ProductViews

router = DefaultRouter()
router.register(r'categories', CategoryViews, basename='category')
router.register(r'products', ProductViews, basename='product')

urlpatterns = router.urls

# from django.urls import path
# from product.views import CategoryViews, ProductViews, ProductRelatedView

# urlpatterns = [
#     path('categories/', CategoryViews.as_view(), name='categories'),
#     path('products/', ProductViews.as_view(), name='products'),
#     path('products/<int:pk>/related/', ProductRelatedView.as_view(), name='product-related'),
# ]
