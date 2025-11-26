from django.shortcuts import render
from.models import Event
from.models import Booking
from.forms import BookingForm

# Create your views here.
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')

def booking(request):
    return render(request,'booking.html')
def contact(request):
    return render(request,'contact.html')
def events(request):
    dict_event={
        'event':Event.objects.all()
    }
    return render(request,'events.html',dict_event)
def booking(request):
    if request.method == "POST":
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'confirmation.html')
    form=BookingForm()
    dict_form={
        'form':form
    }
    return render(request,'booking.html',dict_form)       
def gallery(request):
    return render(request, 'gallery.html')