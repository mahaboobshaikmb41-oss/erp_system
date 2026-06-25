from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User
from apps.masterdata.models import Company


class CompanyViewPermissionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="clerk", password="StrongPass123")

    def test_anonymous_user_redirected_to_login(self):
        response = self.client.get(reverse("masterdata:company-list"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_user_without_permission_gets_403(self):
        self.client.login(username="clerk", password="StrongPass123")
        response = self.client.get(reverse("masterdata:company-list"))
        self.assertEqual(response.status_code, 403)

    def test_user_with_permission_can_view_list(self):
        permission = Permission.objects.get(codename="view_company")
        self.user.user_permissions.add(permission)
        self.client.login(username="clerk", password="StrongPass123")
        response = self.client.get(reverse("masterdata:company-list"))
        self.assertEqual(response.status_code, 200)

    def test_user_with_add_permission_can_create_company(self):
        permission = Permission.objects.get(codename="add_company")
        self.user.user_permissions.add(permission)
        self.client.login(username="clerk", password="StrongPass123")
        response = self.client.post(
            reverse("masterdata:company-create"),
            {"name": "Acme Corp", "currency_code": "INR"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Company.objects.filter(name="Acme Corp").exists())
