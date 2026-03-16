from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Courses
from .serializers import CourseSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

# Create your views here.

class CourseAPI(APIView):
    @extend_schema(
        summary="Create new Course",
        description="Get list of all Courses and create new Course",
        parameters=[OpenApiParameter('id', OpenApiTypes.INT, OpenApiParameter.QUERY)],
        responses={200: CourseSerializer(many=True)},
        tags=['master-Courses']
    )
    def get(self,request, pk=None):
        if pk:
            try:
                course = Courses.objects.get(id=pk)
                serializer = CourseSerializer(course)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Courses.DoesNotExist:
                return Response({"error": "Course Not found"}, status=status.HTTP_404_NOT_FOUND)
        else:
            courses = Courses.objects.all()
            serializer = CourseSerializer(courses, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create new Course data",
        request=CourseSerializer,
        responses={201: CourseSerializer},
        tags=['master-Courses']
    )

    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            course = Courses.objects.get(id=pk)
        except Courses.DoesNotExist:
            return Response({"error":"Course not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request, pk):
        try:
            course = Courses.objects.get(id=pk)
        except Courses.DoesNotExist:
            return Response({"error":"Course not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            course = Courses.objects.get(id=pk)
            course.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Courses.DoesNotExist:
            return Response({"error":"Course not found"}, status=status.HTTP_404_NOT_FOUND)


