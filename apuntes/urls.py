from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ApunteViewSet

router = DefaultRouter()
router.register(r'apuntes', ApunteViewSet, basename='apunte')

urlpatterns = [
    path('', include(router.urls)),
]
