from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from .validators import validate_egyptian_phone_number
from .managers import CustomUserManager


class User(AbstractUser):
    """
    Custom user model where email is the unique identifier for authentication.
    """
    username = None
    email = models.EmailField(_('email address'), unique=True)
    first_name = models.CharField(_('first name'), max_length=150, blank=False)
    last_name = models.CharField(_('last name'), max_length=150, blank=False)
    mobile_phone = models.CharField(
        _('mobile phone'),
        max_length=20,
        validators=[validate_egyptian_phone_number],
        help_text=_('Enter a valid Egyptian phone number (e.g., 01012345678 or +201012345678).')
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'mobile_phone']

    objects = CustomUserManager()

    def __str__(self):
        return self.email
