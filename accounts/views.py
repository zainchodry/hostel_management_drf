from django.shortcuts import render, redirect
from rest_framework import generics, status, permissions
from . models import *
from . serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.views import APIView
from rest_framework.response import Response
import random
from django.contrib.auth.hashers import make_password
import time
from .utils import send_otp_email
from . permissions import *
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

OTP_STORAGE = {} 
OTP_EXPIRY = 300

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get('refresh')
        if refresh_token is None:
            return Response({"detail":"Refresh Token is Required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail":"Logout Successfully"}, status=status.HTTP_205_RESET_CONTENT)
        except TokenError:
            return Response({"detail":"Invalid or Expired Token"}, status=status.HTTP_400_BAD_REQUEST)
        
class ChangePasswordView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={'request':request})
        serializer.is_valid(raise_exception=True)
        return Response({"detail":"Password Updated Successfully"}, status=status.HTTP_200_OK)
    

class ForgotPasswordView(generics.GenericAPIView):
    serializer_class = ForgotPasswordSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]

        if not User.objects.filter(email=email).exists():
            return Response(
                {"error": "User with this email does not exist"},
                status=404,
            )

        otp = str(random.randint(100000, 999999))

        OTP_STORAGE[email] = {
            "otp": otp,
            "time": time.time(),
        }

        send_otp_email(email, otp)

        return Response({
            "message": "OTP sent successfully"
        })


class ResetPasswordView(generics.GenericAPIView):
    serializer_class = ResetPasswordSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        otp = serializer.validated_data["otp"]
        new_password = serializer.validated_data["new_password"]

        data = OTP_STORAGE.get(email)

        if not data:
            return Response({"error": "OTP not found"}, status=400)

        if time.time() - data["time"] > OTP_EXPIRY:
            return Response({"error": "OTP expired"}, status=400)

        if data["otp"] != otp:
            return Response({"error": "Invalid OTP"}, status=400)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        user.set_password(new_password)
        user.save()

        OTP_STORAGE.pop(email, None)

        return Response({"message": "Password reset successful"})


class MyProfileView(generics.RetrieveUpdateAPIView):
    """
    Logged-in user profile
    """

    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return Profile.objects.get(user=self.request.user)
    
class ProfileListView(generics.ListAPIView):
    """
    Admin/Staff can view all profiles
    """

    queryset = Profile.objects.select_related("user").all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ["user__email", "phone"]

class ProfileDetailView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]