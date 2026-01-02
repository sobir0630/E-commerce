from rest_framework import serializers
from users.models.models import UserRegister

class UserRegisterSerilizer(serializers.ModelSerializer):
    class Meta:
        model  = UserRegister
        fields = "__all__"
