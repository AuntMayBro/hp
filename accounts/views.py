from django.shortcuts import render, redirect
from django.views.generic import FormView, TemplateView
from django.contrib.auth.views import LoginView
from django.contrib.auth import login, logout
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import SignupForm
from .models import User

class SignupView(FormView):
    template_name = 'accounts/signup.html'
    form_class = SignupForm
    
    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)

    def get_success_url(self):
        user = self.request.user
        if user.is_authenticated:
            if user.user_type == 'Patient':
                return reverse_lazy('accounts:patient_dashboard')
            elif user.user_type == 'Doctor':
                return reverse_lazy('accounts:doctor_dashboard')
        return reverse_lazy('login')

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    
    def get_success_url(self):
        user = self.request.user
        if user.is_authenticated:
            if user.user_type == 'Patient':
                return reverse_lazy('accounts:patient_dashboard')
            elif user.user_type == 'Doctor':
                return reverse_lazy('accounts:doctor_dashboard')
        return reverse_lazy('login')

class PatientDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/dashboard_patient.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = self.request.user
        return context

class DoctorDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/dashboard_doctor.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = self.request.user
        return context

def user_logout(request):
    logout(request)
    return redirect('accounts:login')