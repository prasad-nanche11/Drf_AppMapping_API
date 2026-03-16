from django.urls import path
from .views import VendorAPI

urlpatterns = [
    path('vendors/', VendorAPI.as_view(), name='vendor-list'),
    path('vendors/<int:pk>/', VendorAPI.as_view(), name='vendor-details')
]