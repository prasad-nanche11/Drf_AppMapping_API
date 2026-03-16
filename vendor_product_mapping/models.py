from django.db import models

# Create your models here.

class VendorProductMapping(models.Model):
    vendor = models.ForeignKey("vendor.Vendors", on_delete=models.CASCADE, related_name="vendor_products")
    product = models.ForeignKey("product.Products", on_delete=models.CASCADE, related_name="product_vendors")
    primary_mapping = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints =[
            models.UniqueConstraint(fields= ['vendor', 'product'], name = 'unique_vendor_product'),
            models.UniqueConstraint(
                fields= ["vendor"],
                condition= models.Q(primary_mapping=True),
                name = 'unique_primary_product_per_vendor'
            )
        ]

    def save(self, *args, **kwargs):
        if self.primary_mapping:
            VendorProductMapping.objects.filter(vendor=self.vendor, primary_mapping=True).update(primary_mapping=False)
        super().save(*args, **kwargs)



