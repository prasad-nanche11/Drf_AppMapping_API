from rest_framework import serializers
from .models import ProductCourseMapping
from product.serializers import ProductSerializer
from course.serializers import CourseSerializer

class ProductCourseMappingSerializer(serializers.ModelSerializer):
    product_details = ProductSerializer(source='product', read_only=True)
    course_details = CourseSerializer(source='course', read_only=True)

    class Meta:
        model = ProductCourseMapping
        fields = [
            "id",
            "product",
            "product_details",
            "course",
            "course_details",
            "primary_mapping",
            "created_at",
            "updated_at"
        ]

    def validate(self, data):
        product = data.get('product')
        course = data.get('course')

        if not self.instance:
            if ProductCourseMapping.objects.filter(product=product, course=course).exists():
                raise serializers.ValidationError(
                    "This product and course mapping already exists!"
                )
        return data