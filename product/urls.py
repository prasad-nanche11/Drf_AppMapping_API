from django.urls import path
from .views import ProductAPI

urlpatterns = [
    path('products/', ProductAPI.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductAPI.as_view(), name='product-details')
]