from django.urls import path
from .views import JobCreateAPIView, JobDetailView, JobListAPIView

urlpatterns = [
    path("jobs/", JobListAPIView.as_view()),
    path("jobs/create/", JobCreateAPIView.as_view()),
    path("jobs/<int:pk>/", JobDetailView.as_view()),
]