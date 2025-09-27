from django.shortcuts import render
from .serializers import StudentSerializer, CourseSerializer
from rest_framework import viewsets
from .models import Student, Course

# Create your views here.

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

def index(request):
    return 'Hello World!'