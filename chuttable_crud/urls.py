from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ChuttableViewSet

router = DefaultRouter()
router.register(r'chuttables', ChuttableViewSet, basename='chuttable')

urlpatterns = [
    path('', include(router.urls)),
]
