from rest_framework import routers
from django.urls import path
from .views import Authenticate_Users,Register_Employee

urlpatterns = [
    path('users/', Authenticate_Users.as_view(), name='users'),
    path('register-employee/', Register_Employee.as_view(), name='register_employee'),
]