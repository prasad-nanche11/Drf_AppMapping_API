from django.db import models

# Create your models here.
class ProductCourseMapping(models.Model):
    product = models.ForeignKey("product.Products", on_delete=models.CASCADE, related_name="product_courses")
    course = models.ForeignKey("course.Courses", on_delete=models.CASCADE, related_name="course_products")
    primary_mapping = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints =[
            models.UniqueConstraint(fields= ['product', 'course'],name = 'unique_product_course'),
            models.UniqueConstraint(
                fields=["product"],
                condition = models.Q(primary_mapping=True),
                name = "unique_primary_course_per_product"
            )
        ]

    def save(self, *args, **kwargs):
        if self.primary_mapping:
            ProductCourseMapping.objects.filter(product=self.product, primary_mapping = True).update(primary_mapping=False)
        super().save(*args, **kwargs)