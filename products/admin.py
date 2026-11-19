
from django.contrib import admin
from .models import products

# Register your models here.
@admin.register(products)
class productsAdmin(admin.ModelAdmin):
    list_display=(
        'name',
        'description',
        'Category',
        'location',
        'date',
        'status',
        'student',
        'picture',

    )