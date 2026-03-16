from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Certifications
from .serializers import CertificationSerializer
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
# Create your views here.

class CertificationAPI(APIView):
    @extend_schema(
        summary="Create new Certificate data",
        description="Get list of all Certifications and create new Certifications",
        parameters=[OpenApiParameter('id', OpenApiTypes.INT, OpenApiParameter.QUERY)],
        responses={200: CertificationSerializer(many=True)},
        tags=['master-Certifications']
    )
    def get(self,request, pk=None):
        if pk:
            try:
                certification = Certifications.objects.get(id=pk)
                serializer = CertificationSerializer(certification)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Certifications.DoesNotExist:
                return Response({"error": "certificate Not found"}, status=status.HTTP_404_NOT_FOUND)
        else:
            certification = Certifications.objects.all()
            serializer = CertificationSerializer(certification, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create new Certification data",
        request=CertificationSerializer,
        responses={201: CertificationSerializer},
        tags=['master-Certifications']
    )

    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        try:
            certification = Certifications.objects.get(id=pk)
        except Certifications.DoesNotExist:
            return Response({"error":"Certificate not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CertificationSerializer(certification, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request, pk):
        try:
            certificate = Certifications.objects.get(id=pk)
        except Certifications.DoesNotExist:
            return Response({"error":"Certificate not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = CertificationSerializer(certificate, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            certificate = Certifications.objects.get(id=pk)
            certificate.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Certifications.DoesNotExist:
            return Response({"error":"Certificate not found"}, status=status.HTTP_404_NOT_FOUND)



