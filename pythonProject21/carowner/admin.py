from django.contrib import admin
from .models import Detail


@admin.register(Detail)
class Car(admin.ModelAdmin):
    list_display = ('id', 'name', 'contact_no', 'car_name', 'fuel_type', 'car_no')
