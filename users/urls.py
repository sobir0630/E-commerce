from django.urls import path, include
from rest_framework.routers import DefaultRouter

from users.views.views import UserRegisterSerializerView

router = DefaultRouter()
router.register(r'auth', UserRegisterSerializerView, basename="auth")

urlpatterns = router.urls