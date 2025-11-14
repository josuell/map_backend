from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from api.models import bati_overpass_mapping
from api.models import bati_overpass as api_bati_overpass

# Mapping des champs


gpkg_file = Path(__file__).resolve().parent.parent / 'data/amenity.gpkg'


def run(verbose=True):
    lm = LayerMapping(
        api_bati_overpass,
        str(gpkg_file),
        bati_overpass_mapping,
        layer='amenity_marseille',
        transform=False,
        encoding='utf-8',
    )
    lm.save(strict=True, verbose=verbose)