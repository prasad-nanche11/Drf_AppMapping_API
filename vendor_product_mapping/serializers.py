from rest_framework import serializers
from .models import VendorProductMapping
from vendor.serializers import VendorSerializer
from product.serializers import ProductSerializer

class VendorProductMappingSerializer(serializers.ModelSerializer):
    vendor_details = VendorSerializer(source='vendor', read_only=True)
    product_details = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = VendorProductMapping
        fields = "__all__"
        depth=1

    def validate(self, data):
        vendor = data.get('vendor')
        product = data.get('product')

        if not self.instance:
            if VendorProductMapping.objects.filter(vendor=vendor, product=product).exists():
                raise serializers.ValidationError(
                    "This Vendor and product mapping already exists!"
                )
        return data