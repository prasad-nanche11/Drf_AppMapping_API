from django.contrib import admin
from .models import VendorProductMapping
# Register your models here.

@admin.register(VendorProductMapping)
class VendorProductMappingAdmin(admin.ModelAdmin):
    list_display = ('vendor', 'product', 'created_at')
    list_filter = ('vendor', 'product')
    search_fields = ('vendor__name', 'product_name')



