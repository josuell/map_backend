from rest_framework import viewsets
from .models import BatiSansResidentielsModel
from .serializers import BatiSansResidentielsSerializer


class BatiSansResidentielsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BatiSansResidentielsModel.objects.all()
    serializer_class = BatiSansResidentielsSerializer
