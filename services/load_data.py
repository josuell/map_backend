from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from api.models import bati_marseille_mapping
from api.models import bati_marseille as api_bati_marseille

# Mapping des champs


gpkg_file = Path(__file__).resolve().parent.parent / 'data/bati.gpkg'


def run(verbose=True):
    lm = LayerMapping(
        api_bati_marseille,
        str(gpkg_file),
        bati_marseille_mapping,
        layer='bati_sans_residentiels__ffo',
        transform=False,
        encoding='utf-8',
    )
    lm.save(strict=True, verbose=verbose)