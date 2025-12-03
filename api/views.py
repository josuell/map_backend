from vectortiles.views import MVTView
from django.shortcuts import render
from api.layers.layers import (
    BatiMarseillesLayer,
    GroundGrip,
    BatiOverpass,
    BatiSchools,
    BatiHealthcare,
    BatiCollege,
    BatiLycee,
    BatiHospital,
    ZoneInondable,
    ZoneInondableBleuFonce,
    ZoneInondableRouge,
    ZoneInondableViolette,
    ZoneInondableBleuClair,
    RailwayStation
)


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
    layer_classes = [BatiOverpass, BatiSchools, BatiHealthcare, BatiCollege, BatiLycee, BatiHospital]


class ZoneInondableMVTView(MVTView):
    """
    Vue MVT pour les bâtiments Overpass.
    Endpoints:
        GET /api/tiles/batiments/ppri/{z}/{x}/{y}.pbf
    """
    layer_classes = [ZoneInondable, ZoneInondableBleuFonce, ZoneInondableRouge, ZoneInondableViolette, ZoneInondableBleuClair]


class RailwayStationMVTView(MVTView):
    """
    Vue MVT pour les gares ferroviaires.
    Endpoints:
        GET /api/tiles/railway_stations/{z}/{x}/{y}.pbf
    """
    layer_classes = [RailwayStation]


def mvt_viewer(request):
    """
    Vue pour le visualiseur de tuiles vectorielles.
    """
    context = {
        'tile_url': request.build_absolute_uri('/api/tiles/batiments/{z}/{x}/{y}.pbf'),
    }
    return render(request, 'mvt_viewer.html', context)
