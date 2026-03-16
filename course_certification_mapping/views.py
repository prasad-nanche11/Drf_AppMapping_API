from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

# Create your views here.

class CourseCertificationMappingAPI(APIView):
    @extend_schema(
        summary="This API gives you all mapping related to Course and Certification",
        description="Get complete list of Course and Certification mapping, also can search by course_id",
        parameters=[OpenApiParameter('course_id', OpenApiTypes.INT, OpenApiParameter.QUERY)],
        responses={200: CourseCertificationMappingSerializer(many=True)}
    )
    def get(self, request, pk=None):
        if pk:
            mapping = CourseCertificationMapping.objects.filter(id=pk).first()
            if mapping:
                return Response(CourseCertificationMappingSerializer(mapping).data)
            return Response({'error':'Not found'}, status=404)
        mappings = CourseCertificationMapping.objects.all()

        course_id = request.query_params.get('course_id')
        if course_id:
            if course_id.isdigit():
                mappings = mappings.filter(course_id=course_id)
            else:
                return Response({'error': 'Invalid Course id! Please provide numeric id'},
                                status=status.HTTP_400_BAD_REQUEST)

        serializer = CourseCertificationMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create new Mapping",
        request=CourseCertificationMapping,
        responses={201: CourseCertificationMapping}
    )

    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            mapping = CourseCertificationMapping.objects.get(id=pk)
        except CourseCertificationMapping.DoesNotExist:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseCertificationMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        try:
            mapping = CourseCertificationMapping.objects.get(id=pk)
        except CourseCertificationMapping.DoesNotExist:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseCertificationMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            mapping = CourseCertificationMapping.objects.get(id=pk)
            mapping.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except CourseCertificationMapping.DoesNotExist:
            return Response({"error": "Mapping not found"}, status=status.HTTP_404_NOT_FOUND)


