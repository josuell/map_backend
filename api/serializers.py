from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import BatiSansResidentiels


class BatiSansResidentielsSerializer(GeoFeatureModelSerializer):
    class Meta:
        model = BatiSansResidentiels
        geo_field = "geom"
        fields = ('code_commune_insee',)
        