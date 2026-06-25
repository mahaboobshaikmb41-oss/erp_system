from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import Role, User


class LoginTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="jdoe", password="StrongPass123")

    def test_login_succeeds_with_correct_credentials(self):
        response = self.client.post(
            reverse("accounts:login"), {"username": "jdoe", "password": "StrongPass123"}
        )
        self.assertEqual(response.status_code, 302)

    def test_login_fails_with_wrong_password(self):
        response = self.client.post(
            reverse("accounts:login"), {"username": "jdoe", "password": "wrong"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_inactive_user_session_is_force_logged_out(self):
        self.client.login(username="jdoe", password="StrongPass123")
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.get(reverse("accounts:profile"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response.url)


class RoleTests(TestCase):
    def test_role_wraps_group_and_str_returns_group_name(self):
        group = Group.objects.create(name="Sales Executive")
        role = Role.objects.create(group=group, description="Can create sales orders")
        self.assertEqual(str(role), "Sales Executive")
