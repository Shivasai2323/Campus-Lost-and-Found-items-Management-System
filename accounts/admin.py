from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin
# Register your models here.
@admin.register(User)
class customuseradmin(UserAdmin):
    list_display=(
        'username',
        'email',
        'mobile_number',
        'department',
        'roll_number',
    )