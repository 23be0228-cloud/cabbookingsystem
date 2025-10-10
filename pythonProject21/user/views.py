from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

from . import form1
from .form import Registration
from .models import Ola
from .models import Intern
from django.core.mail import send_mail
from olasystem import settings
from .form1 import Complain


def index(request):
    template = loader.get_template('home.html')
    return HttpResponse(template.render())


def second(request):
    template = loader.get_template('gallery.html')
    return HttpResponse(template.render())


def third(request):
    if request.method == 'POST':
        fm = Registration(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            pp = fm.cleaned_data['pickup_pt']
            dp = fm.cleaned_data['drop_pt']
            cont = fm.cleaned_data['contact']
            pm = fm.cleaned_data['payment_mode']
            lg = fm.cleaned_data['luggage']
            ps = fm.cleaned_data['passenger']

            print(nm)
            print(pp)
            print(dp)
            print(cont)
            print(pm)
            print(lg)
            print(ps)
            reg = Ola(name=nm, pickup_pt=pp, drop_pt=dp, contact=cont, payment_mode=pm, luggage=lg, passenger=ps)
            reg.save()


    else:
        fm = Registration()
    return render(request, 'booking.html', {'form': fm})


def fourth(request):
    jkinterns = Intern.objects.all().values()
    template = loader.get_template('contact.html')
    context = {
        'jkinterns': jkinterns,

    }
    return HttpResponse(template.render(context, request))


def fifth(request):
    if request.method == 'POST':
        fm = Complain(request.POST)
        if fm.is_valid():
            subject = "complain"
            name = fm.cleaned_data['name']
            email = fm.cleaned_data['email']
            contact = fm.cleaned_data['contact']
            message = fm.cleaned_data['message']
            to = 'shilpahirulkar802@gmail.com'
            msg = f"hello{name}\n,want ot register complain regarding{message}\n contact detail are {contact}"
            send_mail(subject, msg, settings.EMAIL_HOST_USER, [to], fail_silently=False, )
            return render(request, 'home.html')
    else:
        fm = Complain()
    return render(request, 'complaint.html', {'form1': fm})


def eight(request):
    template = loader.get_template('rides.html')
    return HttpResponse(template.render())
