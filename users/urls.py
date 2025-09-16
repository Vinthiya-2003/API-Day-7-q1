# users/urls.py
from django.urls import path
from .views import RegisterView, LoginView, UserProfileViewV1, UserProfileViewV2

urlpatterns = [
    path('v1/register/', RegisterView.as_view(), name='register'),
    path('v1/login/', LoginView.as_view(), name='login'),
    path('v1/profile/', UserProfileViewV1.as_view(), name='profile-v1'),
    path('v2/profile/', UserProfileViewV2.as_view(), name='profile-v2'),
]
