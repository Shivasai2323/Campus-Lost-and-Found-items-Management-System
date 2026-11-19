from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    username=models.CharField(max_length=30,blank=False,unique=False)
    email=models.EmailField(blank=False,unique=True)
    department=models.CharField(max_length=50)
    mobile_number=models.CharField(max_length=10)
    roll_number=models.CharField(max_length=10)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['username']
    def __str__(self):
        return self.username
    



