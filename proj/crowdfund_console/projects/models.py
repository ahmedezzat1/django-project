from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator


class Project(models.Model):
    """
    Represents a crowd-funding project.
    """
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='projects'
    )
    title = models.CharField(_('title'), max_length=255)
    details = models.TextField(_('details'))
    target_amount = models.PositiveIntegerField(
        _('target amount'),
        validators=[
            MinValueValidator(1),
            MaxValueValidator(10000000)
        ],
        help_text=_('Target amount in EGP (must be between 1 and 10,000,000).')
    )
    start_date = models.DateField(_('start date'))
    end_date = models.DateField(_('end date'))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def clean(self):
        """
        Custom validation for the model.
        """
        if self.start_date and self.end_date:
            if self.end_date <= self.start_date:
                raise ValidationError(_('End date must be after the start date.'))

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('projects:project_detail', kwargs={'pk': self.pk})


class Donation(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='donations'
    )
    donor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL, # Donor can be null if user is deleted
        related_name='donations',
        blank=True,
        null=True
    )
    amount = models.DecimalField(
        _('amount'),
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)] # Minimum donation of 0.01
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Donation')
        verbose_name_plural = _('Donations')

    def __str__(self):
        return f'{self.donor or "Anonymous"} donated {self.amount} to {self.project.title}'
