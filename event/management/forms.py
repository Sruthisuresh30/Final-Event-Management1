from django import forms
from.models import Booking

class DateInput(forms.DateInput):
    input_type='date'
class BookingForm(forms.ModelForm):
    class Meta:
        model=Booking
        fields='__all__'
        widgets={'booking_date':DateInput(),}
        labels={
            "ee_name" : "Customer Name",
            "ee_phone" : "Customer Phone Number",
            "ee_email" : "Customer Email ID",
            "e_name" : "Customer Name",
            "booking_date" : "Booking Date",
        }