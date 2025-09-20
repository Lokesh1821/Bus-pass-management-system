from django.urls import path
from AdminApp import views
urlpatterns = [
    path('',views.index),
    path('login', views.login),
    path('LogAction', views.LogAction),
    path('AdminHome', views.AdminHome),
    path('AddRoute', views.AddRoute),
    path('AddPassAction', views.AddPassAction),
    path('ViewAppliedUser', views.ViewAppliedUser),
    path('AcceptRequest', views.AcceptRequest),
    path('Renewal', views.Renewal),
    path('AcceptRenew', views.AcceptRenew),

]
