from django.urls import path
from api.views import BatiMarseillesMVTView, mvt_viewer, BatiOverpassMVTView, ZoneInondableMVTView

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
    path('viewer/', mvt_viewer, name='mvt-viewer'),
]