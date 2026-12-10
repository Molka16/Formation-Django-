from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import ListView
from AccountApp.models import Doctor

# Create your views here.
def homePage(request,name):
         return HttpResponse(f"Hello, {name}!")


def listDoctors(request):
    doctors= Doctor.objects.all()
    return render(request, 'Account/listDoctors.html', {'doctors': doctors})

class ListDoctorView(ListView):
    model=Doctor
    template_name='Account/listeDoctors.html'
    context_object_name ='doctors'