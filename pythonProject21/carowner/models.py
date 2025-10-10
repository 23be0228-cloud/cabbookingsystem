from django.db import models


class Detail(models.Model):
    name = models.CharField(max_length=255)
    contact_no = models.CharField(max_length=255)
    car_name = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=70)
    car_no = models.CharField(max_length=70)


