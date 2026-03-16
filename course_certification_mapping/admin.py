from django.contrib import admin
from .models import CourseCertificationMapping
# Register your models here.

@admin.register(CourseCertificationMapping)
class CourseCertificationMappingAdmin(admin.ModelAdmin):
    list_display = ('course', 'certification', 'created_at')
    list_filter = ('course', 'certification')
    search_fields = ('course__name', 'certification_name')

