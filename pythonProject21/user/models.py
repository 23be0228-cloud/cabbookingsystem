from django.db import models


class Ola(models.Model):
    name = models.CharField(max_length=70)
    pickup_pt = models.CharField(max_length=200)
    drop_pt = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    payment_mode = models.CharField(max_length=100)
    luggage = models.CharField(max_length=100)
    passenger = models.CharField(max_length=70)


class Intern(models.Model):
    name = models.CharField(max_length=255)
    contact_no = models.CharField(max_length=255)
    post = models.CharField(max_length=255)


class Complain(models.Model):
    name = models.CharField(max_length=70)
    email = models.EmailField(max_length=70)
    contact = models.IntegerField()
    message = models.CharField(max_length=500)
