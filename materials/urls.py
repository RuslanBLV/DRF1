from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter
from .views import (CourseViewSet, LessonCreateView, LessonListApiView,
                    LessonUpdateApiView, LessonDestroyApiView, LessonRetrieveApiView, LessonSerializer,)
from materials.apps import MaterialsConfig


app_name = MaterialsConfig.name
router = SimpleRouter()
router.register(r'courses', CourseViewSet, basename='courses')


urlpatterns = [
    path('lesson/create/', LessonCreateView.as_view(), name='lesson_create'),
    path('lesson/', LessonListApiView.as_view(), name='lesson_list'),
    path('lesson/<int:pk>/', LessonRetrieveApiView.as_view(), name='lesson_retrieve'),
    path('lesson/<int:pk>/delete/', LessonDestroyApiView.as_view(), name='lesson_delete'),
    path('lesson/<int:pk>/update/', LessonUpdateApiView.as_view(), name='lesson_update'),
] + router.urls
