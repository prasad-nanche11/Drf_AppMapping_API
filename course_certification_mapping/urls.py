from django.urls import path
from .views import CourseCertificationMappingAPI

urlpatterns = [
    path('course-certification-mappings/', CourseCertificationMappingAPI.as_view(), name='course_certification_mapping-list'),
    path('course-certification-mappings/<int:pk>/', CourseCertificationMappingAPI.as_view(), name='course_certification_mapping-details')
]