from django.test import TestCase, Client
from django.urls import reverse
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

from accounts.models import User
from .models import Project


class ProjectModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='testuser@example.com',
            password='password123',
            first_name='Test',
            last_name='User',
            mobile_phone='01012345678',
            is_active=True
        )

    def test_date_validation(self):
        # End date before start date
        with self.assertRaises(ValidationError):
            Project(
                owner=self.user,
                title="Invalid Date Project",
                details="Details",
                target_amount=1000,
                start_date=timezone.now().date(),
                end_date=timezone.now().date() - timedelta(days=1)
            ).clean()

    def test_target_amount_validation(self):
        # Amount too low
        with self.assertRaises(ValidationError):
            Project(
                owner=self.user,
                title="Low Target",
                details="Details",
                target_amount=0
            ).full_clean()

        # Amount too high
        with self.assertRaises(ValidationError):
            Project(
                owner=self.user,
                title="High Target",
                details="Details",
                target_amount=10000001
            ).full_clean()


class ProjectViewTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.owner = User.objects.create_user(
            email='owner@example.com', password='password', is_active=True,
            first_name='Project', last_name='Owner', mobile_phone='01012345678'
        )
        self.other_user = User.objects.create_user(
            email='other@example.com', password='password', is_active=True,
            first_name='Other', last_name='User', mobile_phone='01112345678'
        )
        self.project = Project.objects.create(
            owner=self.owner,
            title="Test Project",
            details="Test Details",
            target_amount=5000,
            start_date=timezone.now().date(),
            end_date=timezone.now().date() + timedelta(days=30)
        )

    def test_project_create_view_permissions(self):
        # Logged out user redirected
        response = self.client.get(reverse('projects:project_create'))
        self.assertEqual(response.status_code, 302)

        # Logged in user can access
        self.client.login(email='other@example.com', password='password')
        response = self.client.get(reverse('projects:project_create'))
        self.assertEqual(response.status_code, 200)

    def test_project_update_view_permissions(self):
        url = reverse('projects:project_update', kwargs={'pk': self.project.pk})
        
        # Logged out user redirected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

        # Non-owner user gets 403 Forbidden
        self.client.login(email='other@example.com', password='password')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

        # Owner can access
        self.client.login(email='owner@example.com', password='password')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_project_delete_view_permissions(self):
        url = reverse('projects:project_delete', kwargs={'pk': self.project.pk})

        # Logged out user redirected
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

        # Non-owner user gets 403 Forbidden
        self.client.login(email='other@example.com', password='password')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 403)

        # Owner can access
        self.client.login(email='owner@example.com', password='password')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
