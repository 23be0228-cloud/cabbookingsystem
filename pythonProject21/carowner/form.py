from .models import Detail
from django.core import validators
from django import forms


class CarRegistration(forms.ModelForm):
    class Meta:
        model = Detail
        fields = ['name', 'contact_no', 'car_name', 'fuel_type', 'car_no']
        labels = {'name': 'Enter name', 'contact_no': 'contact no', 'car_name': 'car name', 'fuel_type': 'fuel type',
                  'car_no': 'car no'}

