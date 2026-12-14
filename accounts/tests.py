from django.test import TestCase
from django.contrib.auth.models import User

from .forms import RegistrationForm


class RegistrationFormTests(TestCase):

    def test_valid_registration(self):
        form = RegistrationForm(data={
            "username": "testuser",
            "email": "test@example.com",
            "password1": "SecurePass!82xQ",
            "password2": "SecurePass!82xQ",
        })

        self.assertTrue(form.is_valid())
        user = form.save()

        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.check_password("SecurePass!82xQ"))

    def test_duplicate_email_is_rejected(self):
        User.objects.create_user(
            username="existinguser",
            email="test@example.com",
            password="AnotherSecure!82xQ",
        )

        form = RegistrationForm(data={
            "username": "newuser",
            "email": "TEST@example.com",
            "password1": "SecurePass!82xQ",
            "password2": "SecurePass!82xQ",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_password_mismatch_is_rejected(self):
        form = RegistrationForm(data={
            "username": "testuser",
            "email": "test@example.com",
            "password1": "SecurePass!82xQ",
            "password2": "DifferentPass!82xQ",
        })

        self.assertFalse(form.is_valid())


class AuthenticationViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="loginuser",
            email="login@example.com",
            password="SecurePass!82xQ",
        )

    def test_registration_creates_user_and_logs_them_in(self):
        response = self.client.post("/accounts/register/", {
            "username": "newuser",
            "email": "new@example.com",
            "password1": "SecurePass!82xQ",
            "password2": "SecurePass!82xQ",
        })

        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.assertIn("_auth_user_id", self.client.session)
        self.assertEqual(response.url, "/dashboard/")

    def test_login_authenticates_user(self):
        response = self.client.post("/accounts/login/", {
            "username": "loginuser",
            "password": "SecurePass!82xQ",
        })

        self.assertEqual(response.status_code, 302)
        self.assertIn("_auth_user_id", self.client.session)
        self.assertEqual(response.url, "/dashboard/")

    def test_logout_ends_session(self):
        self.client.force_login(self.user)

        response = self.client.post("/accounts/logout/")

        self.assertEqual(response.status_code, 302)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertEqual(response.url, "/accounts/login/")
