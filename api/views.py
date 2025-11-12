from vectortiles.views import MVTView
from django.shortcuts import render
from api.models import bati_marseille, bati_overpass
from vectortiles import VectorLayer


class BatiMarseillesLayer(VectorLayer):
    id = "bati_marseille_layer"
    model = bati_marseille
    geometry_field = "geom"
    tile_fields = ('id', 'usage_principal_bdnb_open', 'argiles_alea', 'ffo_bat_mat_toit_txt', 'ffo_bat_nb_niveau', 'zone_inondable')
    srid = 2154


class GroundGrip(VectorLayer):
    id = "ground_grip_layer"
    queryset = bati_marseille.objects.filter(fiabilite_emprise_sol='BONNE')
    geometry_field = "geom"
    tile_fields = ('id', 'usage_principal_bdnb_open', 'fiabilite_emprise_sol')
    srid = 2154

class BatiOverpass(VectorLayer):
    id = "bati_overpass_layer"
    model= bati_overpass
    geometry_field = "geom"
    tile_fields = ('id', 'amenity', 'public_transport', 'building', 'building_levels')
    srid = 2154


class BatiMarseillesMVTView(MVTView):
    """
    Vue MVT pour les bâtiments de Marseille.
    Endpoints:
        GET /api/tiles/batiments/{z}/{x}/{y}.pbf
    """
    layer_classes = [BatiMarseillesLayer, GroundGrip]


class BatiOverpassMVTView(MVTView):
    """
    Vue MVT pour les bâtiments Overpass.
    Endpoints:
        GET /api/tiles/batiments/overpass/{z}/{x}/{y}.pbf
    """
    layer_classes = [BatiOverpass]


def mvt_viewer(request):
    """
    Vue pour le visualiseur de tuiles vectorielles.
    """
    context = {
        'tile_url': request.build_absolute_uri('/api/tiles/batiments/{z}/{x}/{y}.pbf'),
    }
    return render(request, 'mvt_viewer.html', context)
