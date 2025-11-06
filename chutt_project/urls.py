from django.urls import path, include
from rest_framework import routers
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from api import urls as api_urls

router = routers.DefaultRouter()


urlpatterns = [
    path('api/', include(api_urls)),

    # Schéma OpenAPI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Interfaces de documentation
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path('chuttable-crud/', include('chuttable_crud.urls')),
]
