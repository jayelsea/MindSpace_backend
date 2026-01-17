from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TemaViewSet

app_name = 'temas'

router = DefaultRouter()
router.register(r'temas', TemaViewSet, basename='tema')

urlpatterns = [
    path('', include(router.urls)),
]
