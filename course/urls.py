from django.urls import path
from .views import CourseAPI

urlpatterns = [
    path('courses/', CourseAPI.as_view(), name='course-list'),
    path('courses/<int:pk>/', CourseAPI.as_view(), name='course-details')
]