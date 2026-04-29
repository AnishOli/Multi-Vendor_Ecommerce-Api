from django.db import models
from vendors.models import VendorProfile

class Category(models.Model):
    name=models.CharField(max_length=100)
    slug=models.SlugField(unique=True)
    parent=models.ForeignKey('self',null=True,blank=True,on_delete=models.CASCADE)

class Product(models.Model):
    vendor=models.ForeignKey(VendorProfile,on_delete=models.CASCADE,related_name='products')
    category=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    name=models.CharField(max_length=150)
    slug=models.SlugField(unique=True)
    description=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.PositiveIntegerField(default=0)
    active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)