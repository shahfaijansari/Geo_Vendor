from django.db import models
from django.utils import timezone

# Create your models here.

class Contact(models.Model):
    name=models.CharField(max_length=45,null=False)
    email=models.EmailField(max_length=55,null=False)
    question=models.TextField()
    date=models.DateField(default=timezone.now)

class FeedBack(models.Model):
    name=models.CharField(max_length=50,null=False)
    email=models.EmailField(max_length=55,null=False,primary_key=True)
    rating=models.CharField(max_length=5,null=False)
    remarks=models.TextField()
    date=models.DateField(default=timezone.now)

def __str__(self):
    return self.name        #show object in form of string in admin portal




class User(models.Model):
    name=models.CharField(max_length=50,null=False)
    email=models.EmailField(max_length=55,primary_key=True)
    password=models.CharField(max_length=12)
    phone=models.CharField(max_length=12,default="")
    gender=models.CharField(max_length=6)
    address=models.TextField()
    city=models.CharField(max_length=12,default="")
    profile_pic=models.ImageField(upload_to='userProfile_pic/',default="")

class Login(models.Model):
    email=models.EmailField(max_length=55,primary_key=True)
    password=models.CharField(max_length=12)


#for vendor registration-----
class Vendor(models.Model):
    name=models.CharField(max_length=50,null=False)
    email=models.EmailField(max_length=55,primary_key=True)
    password=models.CharField(max_length=12)
    phone=models.CharField(max_length=12,default="")
    address=models.TextField()
    city=models.CharField(max_length=12,default="")
    profile_pic=models.ImageField(upload_to='vendorProfile_pic/',default="")
#for vendor login-------
class VendorLogin(models.Model):
    email=models.EmailField(max_length=55,primary_key=True)
    password=models.CharField(max_length=12)

class BusinessListing(models.Model):
    email=models.EmailField(max_length=50,primary_key=True)
    business_category=models.CharField(max_length=50)
    bussiness_name=models.CharField(max_length=50)
    address=models.CharField(max_length=50)
    city=models.CharField(max_length=50)
    vendor_phone=models.CharField(max_length=10)
    location_lat=models.CharField(max_length=50,null=True)
    location_long=models.CharField(max_length=50, null=True)
    description=models.TextField()
    business_icon=models.CharField(max_length=50)


