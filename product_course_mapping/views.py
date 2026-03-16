from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
# Create your views here.

class ProductCourseMappingAPI(APIView):
    @extend_schema(
        summary="This API gives you all mapping related to product and course",
        description="Get complete list of product and course mapping, also can search by product_id",
        parameters=[OpenApiParameter('product_id', OpenApiTypes.INT, OpenApiParameter.QUERY)],
        responses={200: ProductCourseMappingSerializer(many=True)}
    )
    def get(self, request, pk=None):
        if pk:
            mapping = ProductCourseMapping.objects.filter(id=pk).first()
            if mapping:
                return Response(ProductCourseMappingSerializer(mapping).data)
            return Response({'error':'Not found'}, status=404)
        mappings = ProductCourseMapping.objects.all()

        product_id = request.query_params.get('product_id')
        if product_id:
            if product_id.isdigit():
                mappings = mappings.filter(product_id=product_id)
            else:
                return Response({'error':'Invalid product id! Please provide numeric id'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = ProductCourseMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create new Mapping",
        request=ProductCourseMappingSerializer,
        responses={201: ProductCourseMappingSerializer}
    )

    def post(self,request):
        serializer = ProductCourseMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            mapping = ProductCourseMapping.objects.get(id=pk)
        except ProductCourseMapping.DoesNotExist:
            return Response({"error":"mapping not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = ProductCourseMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request, pk):
        try:
            mapping = ProductCourseMapping.objects.get(id=pk)
        except ProductCourseMapping.DoesNotExist:
            return Response({"error":"Mapping not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            mapping = ProductCourseMapping.objects.get(id=pk)
            mapping.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ProductCourseMapping.DoesNotExist:
            return Response({"error":"Mapping not found"}, status=status.HTTP_404_NOT_FOUND)