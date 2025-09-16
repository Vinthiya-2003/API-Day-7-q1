from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

class UserProfileTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.token = Token.objects.create(user=self.user)
        self.profile_url_v1 = reverse('profile-v1')
        self.profile_url_v2 = reverse('profile-v2')

    def test_unauthorized_access(self):
        response = self.client.get(self.profile_url_v1)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authorized_access(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        response = self.client.get(self.profile_url_v1)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_throttle_limit(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        for _ in range(5):
            self.client.get(self.profile_url_v1)
        response = self.client.get(self.profile_url_v1)
        self.assertEqual(response.status_code, status.HTTP_429_TOO_MANY_REQUESTS)
