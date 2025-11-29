from django.db import models

# Create your models here.

class Users(models.Model):
    name=models.CharField(max_length=120)
    email=models.EmailField(max_length=200)
    password=models.CharField(max_length=120)
    is_admin = models.BooleanField(default=False) 
class Trains(models.Model):
    source=models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    date=models.DateField()
    availabilty=models.IntegerField()
class Bookings(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE,null=True, blank=True)
    train_details = models.CharField(max_length=300,default="None")
    passengers=models.CharField(max_length=400)


    



    
