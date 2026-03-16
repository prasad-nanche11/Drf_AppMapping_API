from django.urls import path
from .views import ProductCourseMappingAPI

urlpatterns = [
    path('product-course-mappings/', ProductCourseMappingAPI.as_view(), name='product_course-mappings-list'),
    path('product-course-mappings/<int:pk>/', ProductCourseMappingAPI.as_view(), name='product_course-mappings-details')
]