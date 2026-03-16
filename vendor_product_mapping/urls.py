from django.urls import path
from .views import VendorProductMappingAPI

urlpatterns = [
    path('vendor-product-mappings/', VendorProductMappingAPI.as_view(), name='vendor-product-mappings-list'),
    path('vendor-product-mappings/<int:pk>/', VendorProductMappingAPI.as_view(), name='vendor-product-mappings-details')
]