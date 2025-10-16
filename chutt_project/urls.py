from rest_framework import routers
from api.views import BatiSansResidentielsViewSet

router = routers.DefaultRouter()
router.register(r'bati-sans-residentiels', BatiSansResidentielsViewSet)

urlpatterns = router.urls
