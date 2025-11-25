from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from api.models import zone_inondable_mapping
from api.models import zone_inondable as api_zone_inondable

# Mapping des champs


gpkg_file = Path(__file__).resolve().parent.parent / 'data/zone_inondable.gpkg'


def run(verbose=True):
    lm = LayerMapping(
        api_zone_inondable,
        str(gpkg_file),
        zone_inondable_mapping,
        layer='zone_inondable',
        transform=False,
        encoding='utf-8',
    )
    lm.save(strict=True, verbose=verbose)