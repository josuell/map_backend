from django.urls import path
from api.views import BatiMarseillesMVTView, mvt_viewer

urlpatterns = [
    # Endpoint MVT principal
    path(
        'tiles/batiments/<int:z>/<int:x>/<int:y>.pbf',
        BatiMarseillesMVTView.as_view(),
        name='batiments-mvt'
    ),
    path('viewer/', mvt_viewer, name='mvt-viewer'),
]