from django.contrib import admin
from users.models.models import UserRegister

# Register your models here.
@admin.register(UserRegister)
class User(admin.ModelAdmin):
    list_display = ('id', 'username', 'first_name', 'last_name', 'region')
    search_fields = ('username', 'first_name', 'last_name', 'region')
    list_filter = ('region', 'first_name')