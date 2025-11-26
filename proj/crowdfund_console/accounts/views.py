from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from django.views import View

from .forms import CustomUserCreationForm, EmailAuthenticationForm


class RegistrationView(View):
    template_name = 'accounts/register.html'
    form_class = CustomUserCreationForm

    def get(self, request, *args, **kwargs):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Your account has been created successfully. You can now log in.')
            return redirect('accounts:login')
        return render(request, self.template_name, {'form': form})



class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    form_class = EmailAuthenticationForm


class CustomLogoutView(LogoutView):
    next_page = 'projects:project_list'

    def dispatch(self, request, *args, **kwargs):
        messages.success(request, "You have been successfully logged out.")
        return super().dispatch(request, *args, **kwargs)
