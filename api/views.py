from vectortiles.views import MVTView
from django.shortcuts import render
from api.models import bati_marseille, bati_overpass
from vectortiles import VectorLayer
from django.contrib.gis.measure import D
from django.contrib.gis.db.models import Union
from django.contrib.gis.db.models.functions import Transform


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
    geometry_field = "geom"
    model = bati_overpass
    tile_fields = ('id', 'amenity')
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


class BatiNearSchool(VectorLayer):
    id = "bati_near_school_layer"
    model = bati_marseille
    geometry_field = "geom"
    tile_fields = ('id', 'usage_principal_bdnb_open', 'fiabilite_emprise_sol')
    srid = 2154

    def get_queryset(self):
        # On sélectionne les écoles dans BatiOverpass
        ecoles = bati_overpass.objects.all()
        
        if not ecoles.exists():
            return bati_marseille.objects.none()

        # On regroupe toutes les géométries des écoles en une seule (pour optimiser la requête)
        union_geom = ecoles.aggregate(geom_union=Union("geom"))["geom_union"]
        if not union_geom:
            return bati_marseille.objects.none()

        # On filtre les bâtiments dans un rayon de 1.5 km autour de ces écoles
        queryset = bati_marseille.objects.filter(
            geom__dwithin=(union_geom, D(km=0.1))
        )
        print(f"Found {queryset.count()} buildings near schools.")
        return queryset

class BatiNearSchoolMVTView(MVTView):
    """
    Vue MVT pour les bâtiments Overpass.
    Endpoints:
        GET /api/tiles/batiments/near-school/{z}/{x}/{y}.pbf
    """
    layer_classes = [BatiNearSchool]


def mvt_viewer(request):
    """
    Vue pour le visualiseur de tuiles vectorielles.
    """
    context = {
        'tile_url': request.build_absolute_uri('/api/tiles/batiments/{z}/{x}/{y}.pbf'),
    }
    return render(request, 'mvt_viewer.html', context)
