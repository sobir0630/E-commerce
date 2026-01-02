from rest_framework.viewsets import ModelViewSet
from users.serializer.serializer import UserRegisterSerilizer
from users.models.models import UserRegister 


# Create your views here.
class UserRegisterSerializerView(ModelViewSet):
    queryset = UserRegister.objects.all()
    serializer_class = UserRegisterSerilizer
    