from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
import random

from accounts.models import User
from projects.models import Project


class Command(BaseCommand):
    help = 'Creates sample data for the application.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Deleting existing data...'))
        Project.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()

        self.stdout.write(self.style.SUCCESS('Creating sample users...'))
        users = []
        for i in range(5):
            user = User.objects.create_user(
                email=f'user{i}@example.com',
                password='password123',
                first_name=f'User{i}',
                last_name='Test',
                mobile_phone=f'0101234567{i}',
                is_active=True
            )
            users.append(user)
        
        self.stdout.write(self.style.SUCCESS('Creating sample projects...'))
        for i in range(10):
            owner = random.choice(users)
            start_date = timezone.now().date() + timedelta(days=random.randint(-10, 10))
            end_date = start_date + timedelta(days=random.randint(15, 60))
            Project.objects.create(
                owner=owner,
                title=f'Project Title {i}',
                details=f'This is a sample project number {i}. The goal is to raise funds for a great cause.',
                target_amount=random.randint(1000, 50000),
                start_date=start_date,
                end_date=end_date,
            )

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
