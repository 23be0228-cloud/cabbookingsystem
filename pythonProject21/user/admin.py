from django.contrib import admin
from .models import Ola
from django.contrib import admin
from .models import Intern
from .models import Complain
admin.site.register(Complain)
admin.site.register(Intern)


@admin.register(Ola)
class UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'pickup_pt', 'drop_pt', 'contact', 'payment_mode', 'luggage', 'passenger')



