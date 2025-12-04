from django.urls import path
from api.views import BatiMarseillesMVTView, mvt_viewer, BatiOverpassMVTView, ZoneInondableMVTView, \
    RailwayStationMVTView, SearchAddressAPIView

urlpatterns = [
    # Endpoint MVT principal
    path(
        'tiles/batiments/<int:z>/<int:x>/<int:y>.pbf',
        BatiMarseillesMVTView.as_view(),
        name='batiments-mvt'
    ),
    path(
        'tiles/batiments/overpass/<int:z>/<int:x>/<int:y>.pbf',
        BatiOverpassMVTView.as_view(),
        name='batiments-overpass-mvt'
    ),
    path(
        'tiles/batiments/ppri/<int:z>/<int:x>/<int:y>.pbf',
        ZoneInondableMVTView.as_view(),
        name='zone-inondable-mvt'
    ),
    path(
        'tiles/railway_stations/<int:z>/<int:x>/<int:y>.pbf',
        RailwayStationMVTView.as_view(),
        name='railway-station-mvt'
    ),
    path('viewer/', mvt_viewer, name='mvt-viewer'),
    path('search-uf', SearchAddressAPIView.as_view(), name='search-uf'),
]