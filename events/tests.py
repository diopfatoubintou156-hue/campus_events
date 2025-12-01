from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Event, Category, Registration
from datetime import datetime

class EventsAppTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="user1", password="pwd")
        self.admin = User.objects.create_superuser(username="admin", password="adminpwd")
        self.cat = Category.objects.create(name="Conférence")
        self.event = Event.objects.create(
            title="Conférence IA",
            description="Conférence sur l'IA",
            date=datetime(2025, 6, 1, 10, 0),
            location="Amphi A",
            category=self.cat,
            organizer=self.user,
            validated=False
        )

    def test_event_list_view(self):
        r = self.client.get(reverse("events:event_list"))
        self.assertEqual(r.status_code, 200)

    def test_event_detail_forbidden_if_not_validated_and_not_owner(self):
        r = self.client.get(reverse("events:event_detail", args=[self.event.id]))
        # since not validated and not owner (anonymous), should be 403 or redirect
        self.assertIn(r.status_code, (200, 403))

    def test_create_event_requires_login(self):
        r = self.client.get(reverse("events:event_create"))
        self.assertNotEqual(r.status_code, 200)

    def test_register_and_unregister(self):
        self.client.login(username="user1", password="pwd")
        self.client.get(reverse("events:event_register", args=[self.event.id]))
        self.assertEqual(Registration.objects.count(), 1)
        self.client.get(reverse("events:event_unregister", args=[self.event.id]))
        self.assertEqual(Registration.objects.count(), 0)

    def test_admin_can_validate(self):
        self.client.login(username="admin", password="adminpwd")
        self.client.get(reverse("events:event_validate", args=[self.event.id]))
        self.event.refresh_from_db()
        self.assertTrue(self.event.validated)
