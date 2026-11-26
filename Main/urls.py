from django.views.generic import TemplateView
from rest_framework import routers
from django.urls import path
from .views import live

urlpatterns = [
    path('', live),
]