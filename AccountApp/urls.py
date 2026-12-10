from django.contrib import admin
from django.urls import path

from AccountApp.views import ListDoctorView, homePage, listDoctors

urlpatterns = [
    path('home/<str:name>/',homePage,name='home'),
path('listDoctors/', ListDoctorView.as_view(), name='listDoctors'),]