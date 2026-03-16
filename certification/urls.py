from django.urls import path
from .views import CertificationAPI

urlpatterns = [
    path('certifications/', CertificationAPI.as_view(), name='certification-list'),
    path('certifications/<int:pk>/', CertificationAPI.as_view(), name='certification-details')
]