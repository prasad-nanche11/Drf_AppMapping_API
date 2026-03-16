from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

# Create your views here.

class VendorProductMappingAPI(APIView):
    @extend_schema(
        summary="This API gives you all mapping related to Vendor and product",
        description= "Get complete list of vendor and products mapping, also can search by vendor_id",
        parameters=[OpenApiParameter('vendor_id', OpenApiTypes.INT, OpenApiParameter.QUERY )],
        responses={200:VendorProductMappingSerializer(many=True)}
    )
    def get(self, request, pk=None):
        if pk:
            mapping = VendorProductMapping.objects.filter(id=pk).first()
            if mapping:
                return Response(VendorProductMappingSerializer(mapping).data)
            return Response({'error':'Not found'}, status=404)
        mappings = VendorProductMapping.objects.all()

        vendor_id = request.query_params.get('vendor_id')
        if vendor_id:
            if vendor_id.isdigit():
                mappings = mappings.filter(vendor_id=vendor_id)
            else:
                return Response({'error':'Invalid Vendor id! Please provide numeric id'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = VendorProductMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create new Mapping",
        request=VendorProductMappingSerializer,
        responses={201:VendorProductMappingSerializer}
    )

    def post(self,request):
        serializer = VendorProductMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            mapping = VendorProductMapping.objects.get(id=pk)
        except VendorProductMapping.DoesNotExist:
            return Response({"error":"mapping not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = VendorProductMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request, pk):
        try:
            mapping = VendorProductMapping.objects.get(id=pk)
        except VendorProductMapping.DoesNotExist:
            return Response({"error":"Vendor not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            mapping = VendorProductMapping.objects.get(id=pk)
            mapping.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except VendorProductMapping.DoesNotExist:
            return Response({"error":"Mapping not found"}, status=status.HTTP_404_NOT_FOUND)