from django.test import TestCase, Client
from django.urls import reverse
from django.core.exceptions import ValidationError
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from .models import User
from .validators import validate_egyptian_phone_number


class UserModelTests(TestCase):

    def test_valid_egyptian_phone_number(self):
        try:
            validate_egyptian_phone_number("01012345678")
            validate_egyptian_phone_number("+201112345678")
        except ValidationError:
            self.fail("validate_egyptian_phone_number() raised ValidationError unexpectedly!")

    def test_invalid_egyptian_phone_number(self):
        with self.assertRaises(ValidationError):
            validate_egyptian_phone_number("1234567890")
        with self.assertRaises(ValidationError):
            validate_egyptian_phone_number("01312345678") # Invalid prefix
        with self.assertRaises(ValidationError):
            validate_egyptian_phone_number("0101234567") # Too short


class AuthFlowTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.user_data = {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'mobile_phone': '01012345678',
            'password': 'complexpassword123',
            'password2': 'complexpassword123',
        }
        self.login_data = {
            'username': self.user_data['email'],
            'password': self.user_data['password']
        }

    def test_user_registration_and_activation(self):
        # Register user
        response = self.client.post(reverse('accounts:register'), self.user_data)
        self.assertEqual(response.status_code, 302) # Redirects to login
        self.assertTrue(User.objects.filter(email=self.user_data['email']).exists())
        user = User.objects.get(email=self.user_data['email'])
        self.assertFalse(user.is_active)

        # Inactive user cannot log in
        response = self.client.post(reverse('accounts:login'), self.login_data)
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session) # Not logged in

        # Activate user
        token_generator = PasswordResetTokenGenerator()
        token = token_generator.make_token(user)
        uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
        activation_url = reverse('accounts:activate', kwargs={'uidb64': uidb64, 'token': token})
        
        response = self.client.get(activation_url)
        self.assertEqual(response.status_code, 302) # Redirects to login
        
        user.refresh_from_db()
        self.assertTrue(user.is_active)

        # Active user can log in
        response = self.client.post(reverse('accounts:login'), self.login_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['user'].is_authenticated)

    def test_invalid_activation_link(self):
        # Register user
        self.client.post(reverse('accounts:register'), self.user_data)
        user = User.objects.get(email=self.user_data['email'])
        uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
        
        # Invalid token
        invalid_token = 'invalid-token'
        activation_url = reverse('accounts:activate', kwargs={'uidb64': uidb64, 'token': invalid_token})
        
        response = self.client.get(activation_url, follow=True)
        self.assertContains(response, "Activation link is invalid or has expired.")
        
        user.refresh_from_db()
        self.assertFalse(user.is_active)
