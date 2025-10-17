from vectortiles.views import MVTView
from django.shortcuts import render
from api.models import bati_marseille
from django.views.generic import ListView

class BatiMarseillesMVTView(MVTView):
    """
    Vue MVT pour les bâtiments de Marseille.
    
    Endpoints:
        GET /api/tiles/batiments/{z}/{x}/{y}.pbf
        
    Query Parameters:
        - min_surface: Filtrer par surface minimale
        - type: Filtrer par type de bâtiment
    """
    model = bati_marseille
    vector_tile_layer_name = "batiments"
    vector_tile_content_type = "application/x-protobuf"
    vector_tile_geom_name = "geom"
    def get_queryset(self):
        return self.model.objects.all()
    
    
        
   
    


def mvt_viewer(request):
    """
    Vue pour le visualiseur de tuiles vectorielles.
    """
    context = {
        'tile_url': request.build_absolute_uri('/api/tiles/batiments/{z}/{x}/{y}.pbf'),
    }
    return render(request, 'mvt_viewer.html', context)
