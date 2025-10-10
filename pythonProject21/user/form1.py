from .models import Complain
from django.core import validators
from django import forms


class Complain(forms.ModelForm):
    class Meta:
        model = Complain
        fields = ['name', 'email', 'contact', 'message']
        labels = {'name': 'Enter Name', 'email': 'Enter Email', 'contact': 'Enter Contact', 'message': 'Enter Message'}