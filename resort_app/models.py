from django import forms
from django.db import models
from django.contrib.auth.models import AbstractUser

from django.contrib.auth.models import User


# Create your models here.
class UserModel(AbstractUser):
    userprofile=models.ImageField(upload_to="userProfile")

# class Category(models.Model):
#     #fields of the model
#     title = models.CharField(max_length = 200)
#     description = models.TextField()
#     def  __str__(self):
#         return self.title
    
# class CategoryModel(models.Model):
#     title = models.CharField(max_length=255)
#     description = models.TextField()
#     image = models.ImageField(upload_to='category_images/', null=True, blank=True)
#     def  __str__(self):
#         return self.title

class Category(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='category_images/', null=True, blank=True)

    def __str__(self):
        return self.title

# models.py
class YourModel(models.Model):
    image = models.ImageField(upload_to='images/')

# forms.py
class YourImageUploadForm(forms.ModelForm):
    class Meta:
        model = YourModel
        fields = ['image']



class Room(models.Model):
    #fields of the model
    rno = models.IntegerField()
    rtype = models.TextField()
    rprice = models.IntegerField()
    def  __str__(self):
        return self.rno
    
class StaffModel(models.Model):
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=25)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    specialization = models.CharField(max_length=25)
    experience_years = models.PositiveIntegerField() 
    profile_photo = models.ImageField(upload_to="staff/profile/")

class Guest(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()

    def __str__(self):
        return self.name
    
class passwordToken(models.Model):
    email = models.EmailField(max_length=30)
    otp = models.CharField(max_length=8, unique=False)
    timestamp = models.DateTimeField(auto_now_add=True)



