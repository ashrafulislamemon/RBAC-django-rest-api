# views.py

from django.shortcuts import render
from account.renderers import UserRenderer 
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.contrib.auth import authenticate
from account.models import MyUser
from rest_framework.permissions import IsAuthenticated
from account.serializers import UserRegistrationSerializer, UserLoginSerializer, UserProfileSerializer,ChangePasswordSerializer,SendPasswordEmailSendSerializer
from rest_framework_simplejwt.tokens import RefreshToken


# Token generator
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }

# Registration View
class UserRegistrationView(APIView):
    renderer_classes = [UserRenderer]
    
    def post(self, request, format=None):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            user = serializer.save()
            token = get_tokens_for_user(user)
            return Response({"message": "User registered successfully", "token": token}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Login View
class UserLoginView(APIView):
    renderer_classes = [UserRenderer]
    

    def post(self, request, format=None):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            email = serializer.validated_data.get('email')
            password = serializer.validated_data.get('password')
            user = authenticate(email=email, password=password)

            if user is not None:
                token = get_tokens_for_user(user)
                return Response({"message": "Login successful", "token": token}, status=status.HTTP_200_OK)
            return Response({'errors': {'non_field_errors': ["Email or password is not valid"]}}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):
    renderer_classes = [UserRenderer]
    permission_classes = [IsAuthenticated]
    

    def get(self, request, format=None):
        user = request.user
        serializer = UserProfileSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)



class UserCHangePassWordView(APIView):
    renderer_classes = [UserRenderer]
    permission_classes = [IsAuthenticated]

    def post(self, request, format=None):
        
        user = request.user
        serializer = ChangePasswordSerializer(data=request.data,context={'user': user})
        if serializer.is_valid():
            return Response({"message":"password change succesfully"},status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class sendpasswordemailview(APIView):
    renderer_classes = [UserRenderer]
    def post(self, request, format=None):
        serializer=SendPasswordEmailSendSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            return Response({'mgs':"password reset link senf please chcek your email"},status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
           