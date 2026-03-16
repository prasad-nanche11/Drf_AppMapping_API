from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Vendors
from .serializers import VendorSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

# Create your views here.

class VendorAPI(APIView):
    @extend_schema(
        summary="Create new Vendor",
        description="Get list of all Vendors and create new vendors",
        parameters=[OpenApiParameter('id', OpenApiTypes.INT, OpenApiParameter.QUERY)],
        responses={200: VendorSerializer(many=True)},
        tags= ['master-Vendors']
    )
    def get(self,request, pk=None):
        if pk:
            try:
                vendor = Vendors.objects.get(id=pk)
                serializer = VendorSerializer(vendor)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Vendors.DoesNotExist:
                return Response({"error": "Vendor Not found"}, status=status.HTTP_404_NOT_FOUND)
        else:
            vendors = Vendors.objects.all()
            serializer = VendorSerializer(vendors, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create new Vendor data",
        request=VendorSerializer,
        responses={201: VendorSerializer},
        tags=['master-Vendors']
    )

    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            vendor = Vendors.objects.get(id=pk)
        except Vendors.DoesNotExist:
            return Response({"error":"Vendor not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = VendorSerializer(vendor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request, pk):
        try:
            vendor = Vendors.objects.get(id=pk)
        except Vendors.DoesNotExist:
            return Response({"error":"Vendor not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = VendorSerializer(vendor, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            vendor = Vendors.objects.get(id=pk)
            vendor.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Vendors.DoesNotExist:
            return Response({"error":"Vendor not found"}, status=status.HTTP_404_NOT_FOUND)



