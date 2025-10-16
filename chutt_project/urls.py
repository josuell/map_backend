from django.urls import path, include
from rest_framework import routers
from api.views import BatiSansResidentielsViewSet
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

router = routers.DefaultRouter()
router.register(r'bati-sans-residentiels', BatiSansResidentielsViewSet)

urlpatterns = [
    path('api/', include(router.urls)),

    # Schéma OpenAPI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Interfaces de documentation
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
