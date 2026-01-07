
from django.urls import path ,include
from.views import *

urlpatterns = [
    path('register/',register,name='register'),
    path('home/',home,name='home'),
    path('delete/<int:id>/',delete_user,name='delete_user'),
    path('edit/<int:id>/',edit_user,name='edit_user')




]