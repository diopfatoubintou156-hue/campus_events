from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class UsersAppTests(TestCase):

    def test_register_user(self):
        data = {
            "username": "testuser",
            "password1": "StrongPass123!",
            "password2": "StrongPass123!"
        }
        r = self.client.post(reverse("users:register"), data)
        self.assertEqual(User.objects.count(), 1)

    def test_login_page_loads(self):
        r = self.client.get(reverse("users:login"))
        self.assertEqual(r.status_code, 200)

    def test_profile_requires_login(self):
        r = self.client.get(reverse("users:profile"))
        self.assertNotEqual(r.status_code, 200)
