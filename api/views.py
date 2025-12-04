import requests
from vectortiles.views import MVTView
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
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


class SearchAddressAPIView(APIView):
    """ API view to search for addresses using external geocoding services. Endpoints: POST /api/search-address """

    def post(self, request):
        try:
            query = request.data.get("q", "").strip()
            print("QUERY", query)
            if not query:
                return Response([], status=status.HTTP_200_OK)
            api_results = self.search_api_adresse(query)
            return Response(api_results, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def search_api_adresse(self, query, limit=40):
        results = []
        try:
            response = requests.get("https://data.geopf.fr/geocodage/search/",
                                    params={"q": query, "limit": limit, "citycode": "13055"}, timeout=5)
            print("API RESPONSE", response)
            if response.status_code != 200:
                return []
            data = response.json()
            for feature in data.get("features", []):
                geom = feature.get("geometry", {})
                coords = geom.get("coordinates", [None, None])
                props = feature.get("properties", {})
                city = props.get("city", "")
                citycode = props.get("citycode", "")
                postcode = props.get("postcode", "")
                if citycode == "13055":
                    continue
                results.append({
                    "address": props.get("label"),
                    "latitude": coords[1],
                    "longitude": coords[0],
                    "type": props.get("type"),
                    "postcode": postcode,
                    "city": city,
                })
        except Exception as e:
            print("ERROR calling geocoding API:", e)
            return []
        return results