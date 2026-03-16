from django.contrib import admin
from .models import Vendors

# Register your models here.

@admin.register(Vendors)
class VendorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code')
    search_fields = ('name', 'code')