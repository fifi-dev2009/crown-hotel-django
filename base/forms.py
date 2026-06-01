from django.forms import ModelForm
from django.core.exceptions import  ValidationError
from datetime import date
from django import forms

from .models import Booking
from .models import Contact

class BookingForm(ModelForm):
    class Meta:
        model = Booking
        fields = ['room','check_in','check_out','num_guests','num_rooms', 'special_requests']
        widgets = {
            'check_in': forms.DateInput(attrs={'type':'date', 'class':'input-field'}),
            'check_out': forms.DateInput(attrs={'type':'date','class':'input-field'}),
            'num_guests': forms.Select( choices=[( i , f'{i} Guest{"s" if i>1 else ""}') for i in range(1,5)],
             ),
            'room':forms.Select(attrs={'class':'form-control'})
        }



class ContactForm(forms.ModelForm):
    class Meta:
        model= Contact
        fields=['guest_name','guest_email','message']
        


