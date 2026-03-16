from django.contrib import admin
from .models import Certifications

# Register your models here.

@admin.register(Certifications)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code')
    search_fields = ('name', 'code')
