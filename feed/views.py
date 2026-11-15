from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.decorators import action
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import EnquiryStatus
from .seralizer import Enquiry_Seralizer
# Create your views here.

class Feed(viewsets.ModelViewSet):
    queryset=EnquiryStatus.objects.select_related("enquiry_models").all()
    serializer_class=Enquiry_Seralizer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        qs=super().get_queryset().filter(status="UNASSIGNED")
        return qs
