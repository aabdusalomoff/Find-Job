# main/urls.py
from django.urls import path
from .views import HomeView, JobDetailView, add_job

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('job/<int:pk>/', JobDetailView.as_view(), name='job_detail'),
    path('add/', add_job, name='add_job'),  
]