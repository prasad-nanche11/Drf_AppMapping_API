from django.db import models

# Create your models here.

class Certifications(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=50, unique=True, db_index=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name