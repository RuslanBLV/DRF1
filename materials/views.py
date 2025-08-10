from django.shortcuts import render
from rest_framework import viewsets, generics, permissions, parsers
from .models import Course, Lesson
from .serializers import CourseSerializer, LessonSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by('id')
    serializerclass = CourseSerializer
    permissionclasses = permissions.AllowAny
    authenticationclasses = []
    parserclasses = parsers.JSONParser, parsers.FormParser, parsers.MultiPartParser


class LessonListCreateView(generics.ListCreateAPIView):
    serializerclass = LessonSerializer
    permissionclasses = permissions.AllowAny
    authenticationclasses = []
    parserclasses = parsers.JSONParser, parsers.FormParser, parsers.MultiPartParser

    def getqueryset(self):
        qs = Lesson.objects.all().orderby('id')
        courseid = self.request.queryparams.get('course')
        if courseid:
            qs = qs.filter(courseid=courseid)
        return qs


class LessonRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lesson.objects.all()
    serializerclass = LessonSerializer
    permissionclasses = [permissions.AllowAny]
    authenticationclasses = []
    parserclasses = [parsers.JSONParser, parsers.FormParser, parsers.MultiPartParser]
