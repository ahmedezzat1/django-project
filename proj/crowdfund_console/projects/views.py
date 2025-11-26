from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    View, # Import View for handling post requests
)
from django.shortcuts import render, get_object_or_404, redirect # Import render, get_object_or_404, redirect
from .models import Project, Donation # Import Donation
from .forms import ProjectForm, DonationForm # Import DonationForm


class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset().filter(is_active=True)
        user_id = self.request.GET.get('user')
        search_date = self.request.GET.get('search_date')
        search_query = self.request.GET.get('q')

        if user_id:
            queryset = queryset.filter(owner_id=user_id)

        if search_date:
            try:
                # Assuming search_date is in YYYY-MM-DD format
                queryset = queryset.filter(start_date__lte=search_date, end_date__gte=search_date)
            except (ValueError, TypeError):
                # Ignore invalid date formats
                pass

        if search_query:
            queryset = queryset.filter(title__icontains=search_query)

        return queryset


class ProjectDetailView(View): # Change to View to handle POST requests
    template_name = 'projects/project_detail.html'

    def get(self, request, pk):
        project = get_object_or_404(Project, pk=pk)
        donation_form = DonationForm()
        context = {
            'project': project,
            'donation_form': donation_form,
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        project = get_object_or_404(Project, pk=pk)
        donation_form = DonationForm(request.POST)

        if donation_form.is_valid():
            donation = donation_form.save(commit=False)
            donation.project = project
            if request.user.is_authenticated:
                donation.donor = request.user
            donation.save()
            messages.success(request, "Thank you for your donation!")
            return redirect('projects:project_detail', pk=project.pk)
        else:
            messages.error(request, "Please correct the errors in the donation form.")
            context = {
                'project': project,
                'donation_form': donation_form,
            }
            return render(request, self.template_name, context)


class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('projects:project_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        messages.success(self.request, "Project created successfully!")
        return super().form_valid(form)


class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'

    def test_func(self):
        project = self.get_object()
        return self.request.user == project.owner

    def form_valid(self, form):
        messages.success(self.request, "Project updated successfully!")
        return super().form_valid(form)


class ProjectDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Project
    template_name = 'projects/project_confirm_delete.html'
    success_url = reverse_lazy('projects:project_list')

    def test_func(self):
        project = self.get_object()
        return self.request.user == project.owner

    def form_valid(self, form):
        messages.success(self.request, "Project deleted successfully.")
        return super().form_valid(form)
