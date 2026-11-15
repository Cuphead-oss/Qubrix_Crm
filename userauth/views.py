from django.shortcuts import render
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.decorators import action
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny, IsAuthenticated
# Create your views here.

def authenticate_user(user):
    if not user.is_active:
        return Response({"message":"User is not active"},status=status.HTTP_401_UNAUTHORIZED)

    refresh = RefreshToken.for_user(user)
    return(
        {
            'refresh':str(refresh),
            'access':str(refresh.access_token)
        }
    )

class Authenticate_Users(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        username=request.data.get('username')
        password=request.data.get('password')
        user=authenticate(request,username=username,password=password)

        if user is None:
            return Response({"message":"Not allowed"},status=status.HTTP_401_UNAUTHORIZED)

        if user.is_staff or user.is_superuser:
            tokens=authenticate_user(user)
            return Response(tokens,status=status.HTTP_200_OK)

        return Response({"message":"Not allowed"},status=status.HTTP_401_UNAUTHORIZED)

class Register_Employee(APIView):
    permission_classes=[IsAuthenticated]

    def post(self,request):
        username=request.data.get('username')
        email=request.data.get('email')
        password=request.data.get('password')
        if request.user.is_superuser:

            if User.objects.filter(username=username).exists():
                return Response(
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            staff_user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_staff=True)
            return Response({"message":"Employee Sucessfully Registered"},status=status.HTTP_200_OK)
        
        return Response({"message":"Can not Perform this Operation"},status=status.HTTP_401_UNAUTHORIZED)    
