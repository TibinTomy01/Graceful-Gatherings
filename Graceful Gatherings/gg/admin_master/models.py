from django.db import models


class userList(models.Model):
    fullName=models.CharField(max_length=100)
    email=models.EmailField()
    mobile=models.CharField(max_length=15)
    password = models.CharField(max_length=50,default='')



# class BookingList(models.Model):
#     PACKAGE_CHOICES = [
#         (1, 'Package 1'),
#         (2, 'Package 2'),
#         (3, 'Package 3'),
#     ]

#     STATUS_CHOICES = [
#         (1, 'Booked'),
#         (0, 'Cancelled'),
#         (2,'completed')
#     ]

#     user_id = models.IntegerField()
#     name= models.CharField(max_length=255,default='')
#     address = models.CharField(max_length=255)
#     booking_date = models.DateTimeField(auto_now_add=True)
#     date_of_wedding = models.DateField()
#     end_date_of_wedding = models.DateField()
#     guest_count = models.IntegerField()
#     venue = models.CharField(max_length=100)
#     additional_requirement = models.CharField(max_length=255)
#     status = models.IntegerField(choices=STATUS_CHOICES, default=1)
#     selected_package = models.IntegerField(choices=PACKAGE_CHOICES,default='1')
#     contact=models.CharField(max_length=15)
#     email=models.EmailField()


class feedback(models.Model):
    userId=models.ForeignKey(userList, on_delete=models.CASCADE)
    fullName=models.CharField(max_length=100)
    feedback=models.CharField(max_length=255)


class vendor(models.Model):
    # img=models.ImageField()
    fullname=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    mobile=models.IntegerField()
    services_choices=[(1,'phototgraphy'),(2,'venue'),(3,'decorator'),(4,'makeup'),(5,'transportation'),(6,'dj')]
    services=models.IntegerField(choices=services_choices) 
    status_choices=[(1,'active'),(0,'deactive')]
    status=models.IntegerField(choices=status_choices,default=1)  

class service(models.Model):
    addService=models.CharField(max_length=25)


    

