from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='index'),  # ← Match the actual function name
    path('aboutus',views.aboutUs,name='aboutus'),
    path('servicepage',views.servicePage,name='servicepage'),
    path('contactus',views.contactUs,name='contactus'),
    path('add',views.addition, name='add'),
]