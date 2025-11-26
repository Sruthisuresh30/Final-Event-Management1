from django.db import models


# Create your models here.
class Event(models.Model):
    e_name=models.CharField(max_length=250)
    e_des=models.TextField()
    e_image=models.ImageField(upload_to='event')
    def __str__(self):
        return self.e_name

class Booking(models.Model):
    ee_name=models.CharField(max_length=225)
    ee_phone=models.CharField(max_length=10)
    ee_email=models.EmailField()
    e_name=models.ForeignKey(Event,on_delete=models.CASCADE)
    booking_date=models.DateField()
    booked_on=models.DateField(auto_now=True)