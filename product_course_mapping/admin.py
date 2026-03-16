from django.contrib import admin
from .models import ProductCourseMapping
# Register your models here.


@admin.register(ProductCourseMapping)
class ProductCourseMappingAdmin(admin.ModelAdmin):
    list_display = ('product', 'course', 'created_at')
    list_filter = ('product', 'course')
    search_fields = ('product__name', 'course_name')

