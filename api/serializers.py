from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import BatiSansResidentielsModel


class BatiSansResidentielsSerializer(GeoFeatureModelSerializer):
    class Meta:
        model = BatiSansResidentielsModel
        geo_field = "geom"
        fields = ('code_commune_insee',)