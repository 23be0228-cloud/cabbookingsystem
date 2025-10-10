from django.urls import path
from . import views

urlpatterns = [path('ShowData', views.ShowData, name='ShowData')]
