from django.db import models
from datetime import date
from django.contrib.auth.models import User


# Create your models here.
class category(models.Model):
    catname=models.CharField(max_length=200)
    def __str__(self):
        return self.catname

class product(models.Model):
    name=models.CharField(max_length=25)
    price=models.IntegerField(default=0)
    year=models.DateField(default=date.today)
    category=models.ForeignKey(category,on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to='product',null=True,blank=True)
    address=models.CharField(max_length=250,null=True,blank=True)
    description=models.CharField(max_length=250,null=True,blank=True)
    us=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)

    
    def __str__(self):
        return self.name
    
class Profile(models.Model):
    phone=models.CharField(max_length=10)
    image=models.ImageField(upload_to='pro_pic')
    us=models.OneToOneField(User,on_delete=models.CASCADE)

    def __str__(self):
       return str(self.us)     