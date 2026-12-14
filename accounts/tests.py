from django.test import TestCase
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.test import override_settings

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

    def test_login_rejects_wrong_password(self):
        form = AuthenticationForm(data={
            "username": "loginuser",
            "password": "WrongPassword123",
        })

        self.assertFalse(form.is_valid())
        self.assertTrue(form.non_field_errors())

    def test_login_rejects_unknown_username(self):
        form = AuthenticationForm(data={
            "username": "unknownuser",
            "password": "SecurePass82xQ",
        })

        self.assertFalse(form.is_valid())
        self.assertTrue(form.non_field_errors())


@login_required
def protected_test_view(request):
    return HttpResponse("Protected content")


@override_settings(
    ROOT_URLCONF=__name__,
)
class ProtectedPageTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="protecteduser",
            password="SecurePass!82xQ",
        )

    def test_logged_out_user_is_redirected_to_login(self):
        response = self.client.get("/protected-test/")

        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)
        self.assertIn("next=/protected-test/", response.url)

    def test_logged_in_user_can_access_protected_page(self):
        self.client.force_login(self.user)

        response = self.client.get("/protected-test/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"Protected content")


from django.urls import path

urlpatterns = [
    path("protected-test/", protected_test_view),
]
