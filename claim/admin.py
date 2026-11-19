from django.contrib import admin
from .models import claim
# Register your models here.

@admin.register(claim)
class claimAdmin(admin.ModelAdmin):
    list_display=(
        'student',
        'item',
        'date',
    )