from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from rest_framework import generics,permissions,status
from rest_framework.authtoken.models import Token 
from rest_framework.response import Response
from rest_framework.views import APIView 

from .models import *
from .serializers import *

# Create your views here.

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username,password=password)

        if not user:
            return Response(
                {'error':'Login or password dont correct'},
                status=status.HTTP_400_BAD_REQUEST,
                )
        token,_ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.id,
            'username': user.username,
        })
class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(
            user=self.request.user,
            defaults={'full_name': self.request.user.username},
        )
        return profile
    
class SellerProfileCreateView(generics.CreateAPIView):
    queryset = SellerProfile.objects.all()
    serializer_class = SellerProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class SellerProfileDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = SellerProfileSerializer
    permission_classes = [permissions.IsAuthenticated]


    def get_object(self):
        return get_object_or_404(SellerProfile, user=self.request.user)