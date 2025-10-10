from django.shortcuts import render
from .form import CarRegistration
from .models import Detail


def ShowData(request):
    if request.method == 'POST':
        fm = CarRegistration(request.POST)
        if fm.is_valid():
            nm = fm.cleaned_data['name']
            cn = fm.cleaned_data['contact_no']
            crn = fm.cleaned_data['car_name']
            ft = fm.cleaned_data['fuel_type']
            cnn = fm.cleaned_data['car_no']
            print(nm)
            print(cn)
            print(crn)
            print(ft)
            print(cnn)
            reg = Detail(name=nm, contact_no=cn, car_name=crn, fuel_type=ft, car_no=cnn)
            reg.save()

    else:
        fm = CarRegistration()
    return render(request, 'rent.html', {'form': fm})
