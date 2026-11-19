from django.db import models
from accounts.models import User
from products.models import products
# Create your models here.
class claim(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE)
    item=models.ForeignKey(products,on_delete=models.CASCADE)
    date=models.DateField(auto_now=True)

    def __str__(self):
        return str(self.student.username)
    