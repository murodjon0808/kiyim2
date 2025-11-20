from django.contrib.auth import views
from django.urls import path
from .views import *


urlpatterns = [
    path('', home, name='home'),
    path('add-cart/<int:kiyim_id>/',karzinkagaqoshish,name='karzinkagaqoshish'),
    path('register/',registerview,name='register'),
    path('login/',loginview,name='login'),
    path('karzinka/',karzinkanikorish,name='karzinkanikorish'),
    path('add-order/',addorder,name='addorder'),
    path('delete-cart-item/<int:kiyim_id>/',deletecartitem,name='deletecartitem'),
    path('admin_qoshish/',admin_uchun,name='admin_qoshish'),





]