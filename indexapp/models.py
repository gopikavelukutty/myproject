from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Userprofile(AbstractUser):
    name=models.CharField(max_length=100,blank=True,null=True)
    address=models.CharField(max_length=100,blank=True,null=True)
    dob=models.DateField(blank=True,null=True)
    phonenumber=models.CharField(max_length=100,blank=True,null=True)
