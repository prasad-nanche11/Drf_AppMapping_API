from  rest_framework import serializers
from .models import CourseCertificationMapping
from course.serializers import CourseSerializer
from certification.serializers import CertificationSerializer

class CourseCertificationMappingSerializer(serializers.ModelSerializer):
    course_details = CourseSerializer(source='course', read_only=True)
    certification_details = CertificationSerializer(source='certification', read_only=True)

    class Meta:
        model = CourseCertificationMapping
        fields = [
            "id",
            "course",
            "course_details",
            "certification",
            "certification_details",
            "primary_mapping",
            "created_at",
            "updated_at"
        ]

    def validate(self, data):
        course = data.get('course')
        certification = data.get('certification')

        if not self.instance:
            if CourseCertificationMapping.objects.filter(course=course, certification=certification).exists():
                raise serializers.ValidationError(
                    "This course and certification mapping already exists!"
                )
        return data