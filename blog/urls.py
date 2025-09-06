from django.urls import path
from .views import (
    DoctorBlogListView,
    BlogPostCreateView,
    BlogPostDeleteView,
    PatientBlogListView,
    PostDetailView,
)

app_name = 'blog'

urlpatterns = [
    # URLs for Doctors
    path('doctor/posts/', DoctorBlogListView.as_view(), name='doctor_blog_list'),
    path('doctor/post/create/', BlogPostCreateView.as_view(), name='create_post'),
    path('doctor/post/<int:pk>/delete/', BlogPostDeleteView.as_view(), name='delete_post'),
    
    # URL for Patients
    path('posts/', PatientBlogListView.as_view(), name='patient_blog_list'),
    path('posts/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
]