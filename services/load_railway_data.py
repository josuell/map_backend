from pathlib import Path
from django.contrib.gis.utils import LayerMapping
from api.models import railway_station_mapping
from api.models import railway_station as api_railway_station

# Mapping des champs


gpkg_file = Path(__file__).resolve().parent.parent / 'data/railway_station.gpkg'


def run(verbose=True):
    lm = LayerMapping(
        api_railway_station,
        str(gpkg_file),
        railway_station_mapping,
        layer='railway_station',
        transform=False,
        encoding='utf-8',
    )
    lm.save(strict=True, verbose=verbose)