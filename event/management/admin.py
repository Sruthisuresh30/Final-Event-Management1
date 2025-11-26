from django.contrib import admin
from.models import Event
from.models import Booking

# Register your models here.
admin.site.register(Event)

class Event:
    def _str_(self):
        return self.e_name

class Book:
    def __str__(self):
        return self.ee_name
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id','ee_name','ee_phone','ee_email','e_name','booking_date')
    
admin.site.register(Booking,BookingAdmin)
