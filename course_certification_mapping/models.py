from django.db import models

# Create your models here.

class CourseCertificationMapping(models.Model):
    course = models.ForeignKey("course.Courses", on_delete=models.CASCADE, related_name="course_certifications")
    certification = models.ForeignKey("certification.Certifications", on_delete=models.CASCADE, related_name="certification_courses")
    primary_mapping = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields= ['course', 'certification'],name = 'unique_course_certification'),
            models.UniqueConstraint(
                fields=["course"],
                condition=models.Q(primary_mapping=True),
                name="unique_primary_certification_per_course"
            )
        ]

    def save(self, *args, **kwargs):
        if self.primary_mapping:
            CourseCertificationMapping.objects.filter(course=self.course, primary_mapping = True).update(primary_mapping=False)
        super().save(*args, **kwargs)