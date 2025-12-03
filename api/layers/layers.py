
from api.models import bati_marseille, bati_overpass, zone_inondable, railway_station
from vectortiles import VectorLayer
from django.db.models import Q


class BatiMarseillesLayer(VectorLayer):
    id = "bati_marseille_layer"
    model = bati_marseille
    geometry_field = "geom"
    tile_fields = ('id', 'usage_principal_bdnb_open', 'argiles_alea', 'ffo_bat_mat_toit_txt', 'ffo_bat_nb_niveau')
    srid = 2154


class GroundGrip(VectorLayer):
    id = "ground_grip_layer"
    queryset = bati_marseille.objects.filter(fiabilite_emprise_sol='BONNE')
    geometry_field = "geom"
    tile_fields = ('id', 'usage_principal_bdnb_open', 'fiabilite_emprise_sol')
    srid = 2154


class BatiOverpass(VectorLayer):
    id = "bati_overpass_layer"
    geometry_field = "geom"
    model = bati_overpass
    tile_fields = ('full_id', 'amenity')
    srid = 2154


class BatiSchools(VectorLayer):
    id = "bati_schools_layer"
    geometry_field = "geom"
    queryset = bati_overpass.objects.filter(amenity='school')
    tile_fields = ('full_id', 'amenity')
    srid = 2154


class BatiCollege(VectorLayer):
    id = "bati_college_layer"
    geometry_field = "geom"
    queryset = bati_overpass.objects.filter(Q(amenity='college') | Q(school_fr='collège'))
    tile_fields = ('full_id', 'amenity')
    srid = 2154


class BatiLycee(VectorLayer):
    id = "bati_lycee_layer"
    geometry_field = "geom"
    queryset = bati_overpass.objects.filter(school_fr='lycée')
    tile_fields = ('full_id', 'amenity')
    srid = 2154


class BatiHospital(VectorLayer):
    id = "bati_hospital_layer"
    geometry_field = "geom"
    queryset = bati_overpass.objects.filter(amenity='hospital')
    tile_fields = ('full_id', 'amenity')
    srid = 2154


class BatiHealthcare(VectorLayer):
    id = "bati_healthcare_layer"
    geometry_field = "geom"
    queryset = bati_overpass.objects.filter(amenity__in=['hospital', 'clinic', 'doctors', 'pharmacy'])
    tile_fields = ('full_id', 'amenity')
    srid = 2154


class ZoneInondable(VectorLayer):
    id = "zone_inondable_layer"
    geometry_field = "geom"
    model = zone_inondable
    tile_fields = ('id_map', 'id_zone', 'nom', 'codezone', 'srce_geom', 'srce_annee')
    srid = 2154


class ZoneInondableBleuFonce(VectorLayer):
    id = "zone_inondable_bleu_fonce_layer"
    geometry_field = "geom"
    queryset = zone_inondable.objects.filter(nom='BLEU FONCE')
    tile_fields = ('id_map', 'id_zone', 'nom', 'codezone', 'srce_geom', 'srce_annee')
    srid = 2154


class ZoneInondableRouge(VectorLayer):
    id = "zone_inondable_rouge_layer"
    geometry_field = "geom"
    queryset = zone_inondable.objects.filter(nom='ROUGE')
    tile_fields = ('id_map', 'id_zone', 'nom', 'codezone', 'srce_geom', 'srce_annee')
    srid = 2154


class ZoneInondableViolette(VectorLayer):
    id = "zone_inondable_violette_layer"
    geometry_field = "geom"
    queryset = zone_inondable.objects.filter(nom='VIOLETTE')
    tile_fields = ('id_map', 'id_zone', 'nom', 'codezone', 'srce_geom', 'srce_annee')
    srid = 2154


class ZoneInondableBleuClair(VectorLayer):
    id = "zone_inondable_bleu_clair_layer"
    geometry_field = "geom"
    queryset = zone_inondable.objects.filter(nom='BLEU CLAIR')
    tile_fields = ('id_map', 'id_zone', 'nom', 'codezone', 'srce_geom', 'srce_annee')
    srid = 2154


class RailwayStation(VectorLayer):
    id = "railway_station_layer"
    geometry_field = "geom"
    model = railway_station
    tile_fields = ('fid', 'railway', 'subway', 'station', 'entrance')
    srid = 2154