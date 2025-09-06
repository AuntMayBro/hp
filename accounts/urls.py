from django.urls import path
from django.views.generic import RedirectView
from .views import SignupView, CustomLoginView, PatientDashboardView, DoctorDashboardView, user_logout

app_name = 'accounts'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='login', permanent=False)),
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('dashboard/patient/', PatientDashboardView.as_view(), name='patient_dashboard'),
    path('dashboard/doctor/', DoctorDashboardView.as_view(), name='doctor_dashboard'),
    path('logout/', user_logout, name='logout'),
]
