from django import forms
from .models import Project, Donation


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title',
            'details',
            'target_amount',
            'start_date',
            'end_date',
        ]
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['target_amount'].label = "Target Amount (EGP)"


class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ['amount']
