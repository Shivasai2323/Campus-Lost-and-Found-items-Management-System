from django.db import models
from accounts.models import User
# Create your models here.

class products(models.Model):
    status_choices=[
        ('Found', 'Found'),
        ('Lost', 'Lost'),
        ('Claimed', 'Claimed'),
    ]

    name=models.CharField(max_length=250)
    Category=models.CharField(max_length=100)
    description=models.CharField(max_length=250)
    location=models.CharField(max_length=50)
    date=models.DateField(auto_now_add=True)
    status=models.CharField(max_length=10,choices=status_choices,default='Found')
    student=models.ForeignKey(User,on_delete=models.CASCADE)
    picture=models.ImageField(upload_to='img')

    def __str__(self):
        return self.name



