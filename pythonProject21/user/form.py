from .models import Ola
from django.core import validators
from django import forms


class Registration(forms.ModelForm):
    class Meta:
        model = Ola
        fields = ['name', 'pickup_pt', 'drop_pt', 'contact', 'payment_mode', 'luggage', 'passenger']
        labels = {'name': 'Enter name', 'pickup_pt': 'enter pickup point', 'drop_pt': 'enter drop point',
                  'contact': 'enter contact', 'payment_mode': 'enter payment mode', 'luggage': 'enter luggage',
                  'passenger': 'enter passenger'}
        widgets = {'contact': forms.PasswordInput}
