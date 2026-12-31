"""Unit tests for the custom WAYFINDER User model (SRS R1 foundation)."""

from django.contrib.auth import get_user_model
from django.db import IntegrityError
from django.test import TestCase


class CustomUserModelTests(TestCase):
    def setUp(self):
        self.User = get_user_model()

    def test_create_user_hashes_password_and_normalizes_email(self):
        user = self.User.objects.create_user(
            email='Traveler@Example.COM',
            full_name='  Jane Doe  ',
            password='StrongPassword!123',
        )
        self.assertEqual(user.email, 'traveler@example.com')
        self.assertEqual(user.full_name, 'Jane Doe')
        self.assertNotEqual(user.password, 'StrongPassword!123')
        self.assertTrue(user.check_password('StrongPassword!123'))
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertEqual(user.travel_preferences, [])

    def test_create_user_requires_email_and_full_name(self):
        with self.assertRaises(ValueError):
            self.User.objects.create_user(email='', full_name='Jane', password='pw')
        with self.assertRaises(ValueError):
            self.User.objects.create_user(email='a@b.com', full_name='  ', password='pw')

    def test_duplicate_email_rejected(self):
        self.User.objects.create_user(
            email='dup@example.com',
            full_name='User One',
            password='StrongPassword!123',
        )
        with self.assertRaises(IntegrityError):
            self.User.objects.create_user(
                email='dup@example.com',
                full_name='User Two',
                password='StrongPassword!123',
            )

    def test_create_superuser(self):
        admin = self.User.objects.create_superuser(
            email='admin@example.com',
            full_name='Admin User',
            password='AdminPassword!123',
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertTrue(admin.is_active)
        self.assertTrue(admin.check_password('AdminPassword!123'))
