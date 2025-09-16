from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework.throttling import UserRateThrottle

from .serializers import UserRegisterSerializer, UserProfileSerializer

# Register View – anyone can register
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]

# Login View – anyone can login and get token
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({'token': token.key})
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

# Profile View – only authenticated users can access, view, update, delete
class UserProfileViewV1(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]   # ← Authentication required
    throttle_classes = [UserRateThrottle]               # ← Apply rate throttling

    def get_object(self):
        return self.request.user

# Advanced version of profile (example for versioning)
class UserProfileViewV2(UserProfileViewV1):
    def patch(self, request, *args, **kwargs):
        # Example additional functionality for v2
        return super().partial_update(request, *args, **kwargs)
