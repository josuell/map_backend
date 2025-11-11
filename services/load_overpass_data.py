from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from api.models import bati_overpass, bati_overpass_mapping

geojson_file = Path(__file__).resolve().parent.parent / "data/data_overpass.geojson"



def run(verbose=True):
    lm = LayerMapping(
        bati_overpass,
        str(geojson_file),
        bati_overpass_mapping,
        layer=0,               # index de la couche dans le fichier
        transform=False,        
        encoding="utf-8",
    )
    lm.save(strict=True, verbose=verbose)