from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
import re


def validate_egyptian_phone_number(value):
    """
    Validates that the phone number is a valid Egyptian phone number.
    - Starts with 010, 011, 012, 015 followed by 8 digits.
    - Or starts with +2010, +2011, +2012, +2015 followed by 8 digits.
    """
    pattern = r"^(?:\+2)?(01[0125]\d{8})$"
    if not re.match(pattern, value):
        raise ValidationError(
            _('%(value)s is not a valid Egyptian phone number.'),
            params={'value': value},
        )
