from django.urls import path
from PassangerApp import views
urlpatterns = [
    path('login', views.login),
    path('register', views.register),
    path('RegAction', views.RegAction),
    path('LogAction', views.LogAction),
    path('Home', views.Home),
    path('AddRoute', views.AddRoute),
    path('ApplyBuspass', views.ApplyBuspass),
    path('PayAction', views.PayAction),
    path('PaidStatus', views.PaidStatus),
    path('Download', views.Download),
    path('Renewal', views.Renewal),
    path('RenewalAction', views.RenewalAction),
    path('ViewRenewal', views.ViewRenewal)
]
