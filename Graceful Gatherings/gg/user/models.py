from django.db import models
from admin_master.models import userList

# Create your models here.

class Booking_List(models.Model):
    PACKAGE_CHOICES = [(1, 'Package 1'),(2, 'Package 2'),(3, 'Package 3'),]

    STATUS_CHOICES = [(1, 'Booked'),(0, 'Cancelled'),(2,'completed')]

    # user_id = models.IntegerField()
    name= models.CharField(max_length=255,default='')
    address = models.CharField(max_length=255)
    booking_date = models.DateTimeField(auto_now_add=True)
    date_of_wedding = models.DateField()
    end_date_of_wedding = models.DateField()
    guest_count = models.IntegerField()
    venue = models.CharField(max_length=100)
    additional_requirement = models.CharField(max_length=255)
    status = models.IntegerField(choices=STATUS_CHOICES, default=1)
    selected_package = models.IntegerField(choices=PACKAGE_CHOICES,default='1')
    contact=models.CharField(max_length=15)
    email=models.EmailField()

class feedback_db(models.Model):
    # userId=models.ForeignKey(userList, on_delete=models.CASCADE)
    fullName=models.CharField(max_length=100)
    feedback=models.CharField(max_length=255)
