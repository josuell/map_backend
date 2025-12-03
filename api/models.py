from django.contrib.gis.db import models


class bati_marseille(models.Model):
    id = models.AutoField(primary_key=True)
    batiment_groupe_id = models.CharField(max_length=22, null=True, blank=True)
    code_departement_insee = models.CharField(max_length=2, null=True, blank=True)
    s_geom_groupe = models.IntegerField(null=True, blank=True)
    code_iris = models.CharField(max_length=9, null=True, blank=True)
    code_commune_insee = models.CharField(max_length=5, null=True, blank=True)
    libelle_commune_insee = models.CharField(max_length=1024, null=True, blank=True)
    code_epci_insee = models.CharField(max_length=1024, null=True, blank=True)
    contient_fictive_geom_groupe = models.IntegerField(null=True, blank=True)
    cle_interop_adr_principale_ban = models.CharField(max_length=1024, null=True, blank=True)
    libelle_adr_principale_ban = models.CharField(max_length=1024, null=True, blank=True)
    nb_adresse_valid_ban = models.IntegerField(null=True, blank=True)
    fiabilite_cr_adr_niv_1 = models.CharField(max_length=1024, null=True, blank=True)
    fiabilite_cr_adr_niv_2 = models.CharField(max_length=1024, null=True, blank=True)
    argiles_alea = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_bat_l_nature = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_bat_l_usage_1 = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_bat_l_usage_2 = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_bat_l_etat = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_bat_hauteur_mean = models.IntegerField(null=True, blank=True)
    bdtopo_bat_max_hauteur = models.IntegerField(null=True, blank=True)
    bdtopo_bat_altitude_sol_mean = models.IntegerField(null=True, blank=True)
    bdtopo_equ_l_nature = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_equ_l_nature_detaillee = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_equ_l_toponyme = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_zoa_l_nature = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_zoa_l_nature_detaillee = models.CharField(max_length=1024, null=True, blank=True)
    bdtopo_zoa_l_toponyme = models.CharField(max_length=1024, null=True, blank=True)
    bpe_l_type_equipement = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_identifiant_dpe = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_arrete_2021 = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_type_dpe = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_batiment_dpe = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_periode_construction_dpe = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_annee_construction_dpe = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_version = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_date_etablissement_dpe = models.DateTimeField(null=True, blank=True)
    dpe_mix_arrete_date_reception_dpe = models.DateTimeField(null=True, blank=True)
    dpe_mix_arrete_nombre_niveau_logement = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nombre_niveau_immeuble = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_surface_habitable_immeuble = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_habitable_logement = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_conso_5_usages_ep_m2 = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_conso_5_usages_ef_m2 = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_emission_ges_5_usages_m2 = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_classe_bilan_dpe = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_classe_emission_ges = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_classe_conso_energie_arrete_2012 = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_classe_emission_ges_arrete_2012 = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_conso_3_usages_ep_m2_arrete_2012 = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_emission_ges_3_usages_ep_m2_arrete_2012 = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_type_installation_chauffage = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_energie_chauffage = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_chauffage = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_chauffage_anciennete = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_energie_chauffage_appoint = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_chauffage_appoint = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_chauffage_anciennete_appoint = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_chauffage_solaire = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_generateur_chauffage = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_installation_chauffage = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_type_energie_climatisation = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_climatisation = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_climatisation_anciennete = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_installation_ecs = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_energie_ecs = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_ecs = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_ecs_anciennete = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_energie_ecs_appoint = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_ecs_appoint = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_generateur_ecs_anciennete_appoint = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_ecs_solaire = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_generateur_ecs = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_installation_ecs = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_plusieurs_facade_exposee = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_type_ventilation = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_production_energie_renouvelable = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_vitrage = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_materiaux_menuiserie = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_gaz_lame = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_fermeture = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_epaisseur_lame = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_vitrage_vir = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_surface_vitree_nord = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_vitree_sud = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_vitree_ouest = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_vitree_est = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_vitree_horizontal = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_traversant = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_u_baie_vitree = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_uw = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_facteur_solaire_baie_vitree = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_presence_balcon = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_l_orientation_baie_vitree = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_pourcentage_surface_baie_vitree_exterieur = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_type_isolation_mur_exterieur = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_epaisseur_isolation_mur_exterieur_estim = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_materiaux_structure_mur_exterieur = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_epaisseur_structure_mur_exterieur = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_surface_mur_totale = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_mur_exterieur = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_mur_deperditif = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_u_mur_exterieur = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_l_local_non_chauffe_mur = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_local_non_chauffe_principal_mur = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_l_orientation_mur_exterieur = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_isolation_plancher_bas = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_plancher_bas_deperditif = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_surface_plancher_bas_totale = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_plancher_bas_deperditif = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_u_plancher_bas_final_deperditif = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_u_plancher_bas_brut_deperditif = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_l_local_non_chauffe_plancher_bas = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_local_non_chauffe_principal_plancher_bas = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_adjacence_principal_plancher_bas = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_isolation_plancher_haut = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_plancher_haut_deperditif = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_surface_plancher_haut_totale = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_surface_plancher_haut_deperditif = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_u_plancher_haut_deperditif = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_l_local_non_chauffe_plancher_haut = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_local_non_chauffe_principal_plancher_haut = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_adjacence_principal_plancher_haut = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_type_porte = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_surface_porte = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_u_porte = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_classe_inertie = models.CharField(max_length=1024, null=True, blank=True)
    dpe_mix_arrete_deperdition_mur = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_deperdition_baie_vitree = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_deperdition_plancher_bas = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_deperdition_plancher_haut = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_deperdition_pont_thermique = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_deperdition_porte = models.FloatField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_a = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_b = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_c = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_d = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_e = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_f = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_bilan_dpe_g = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_a = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_b = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_c = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_d = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_e = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_f = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_g = models.IntegerField(null=True, blank=True)
    dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_nc = models.IntegerField(null=True, blank=True)
    dvf_open_id_opendata = models.CharField(max_length=60, null=True, blank=True)
    dvf_open_valeur_fonciere = models.FloatField(null=True, blank=True)
    dvf_open_date_mutation = models.DateField(null=True, blank=True)
    dvf_open_nb_locaux_mutee_mutation = models.IntegerField(null=True, blank=True)
    dvf_open_nb_maison_mutee_mutation = models.IntegerField(null=True, blank=True)
    dvf_open_nb_appartement_mutee_mutation = models.IntegerField(null=True, blank=True)
    dvf_open_nb_dependance_mutee_mutation = models.IntegerField(null=True, blank=True)
    dvf_open_nb_locaux_tertiaire_mutee_mutation = models.IntegerField(null=True, blank=True)
    dvf_open_surface_bati_mutee_residencielle_individuelle = models.FloatField(null=True, blank=True)
    dvf_open_surface_bati_mutee_residencielle_collective = models.FloatField(null=True, blank=True)
    dvf_open_surface_bati_mutee_dependance = models.FloatField(null=True, blank=True)
    dvf_open_surface_bati_mutee_tertiaire = models.FloatField(null=True, blank=True)
    dvf_open_surface_terrain_mutee = models.FloatField(null=True, blank=True)
    dvf_open_nb_piece_principale = models.IntegerField(null=True, blank=True)
    dvf_open_prix_m2_local = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_terrain = models.FloatField(null=True, blank=True)
    dvf_open_nb_mutation = models.IntegerField(null=True, blank=True)
    dvf_open_valeur_fonciere_median = models.FloatField(null=True, blank=True)
    dvf_open_valeur_fonciere_moyenne = models.FloatField(null=True, blank=True)
    dvf_open_valeur_fonciere_max = models.FloatField(null=True, blank=True)
    dvf_open_valeur_fonciere_min = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_local_median = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_local_moyen = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_local_max = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_local_min = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_terrain_median = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_terrain_moyen = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_terrain_max = models.FloatField(null=True, blank=True)
    dvf_open_prix_m2_terrain_min = models.FloatField(null=True, blank=True)
    dvf_open_nb_locaux_mutee = models.IntegerField(null=True, blank=True)
    dvf_open_nb_maisons_mutee = models.IntegerField(null=True, blank=True)
    dvf_open_nb_appartement_mutee = models.IntegerField(null=True, blank=True)
    dvf_open_nb_dependance_mutee = models.IntegerField(null=True, blank=True)
    dvf_open_nb_locaux_tertiaire_mutee = models.IntegerField(null=True, blank=True)
    ffo_bat_nb_niveau = models.IntegerField(null=True, blank=True)
    ffo_bat_annee_construction = models.IntegerField(null=True, blank=True)
    ffo_bat_usage_niveau_1_txt = models.CharField(max_length=1024, null=True, blank=True)
    ffo_bat_mat_mur_txt = models.CharField(max_length=1024, null=True, blank=True)
    ffo_bat_mat_toit_txt = models.CharField(max_length=1024, null=True, blank=True)
    ffo_bat_nb_log = models.IntegerField(null=True, blank=True)
    fiabilite_emprise_sol = models.CharField(max_length=7, null=True, blank=True)
    fiabilite_hauteur = models.CharField(max_length=7, null=True, blank=True)
    fiabilite_adresse = models.IntegerField(null=True, blank=True)
    croisement_geospx_reussi = models.IntegerField(null=True, blank=True)
    hthd_nb_pdl = models.FloatField(null=True, blank=True)
    hthd_l_type_pdl = models.CharField(max_length=1024, null=True, blank=True)
    hthd_l_nom_pdl = models.CharField(max_length=1024, null=True, blank=True)
    id_reseau = models.CharField(max_length=1024, null=True, blank=True)
    id_reseau_bdnb = models.CharField(max_length=1024, null=True, blank=True)
    reseau_en_construction = models.IntegerField(null=True, blank=True)
    indicateur_distance_au_reseau = models.CharField(max_length=1024, null=True, blank=True)
    merimee_distance_batiment_historique_plus_proche = models.IntegerField(null=True, blank=True)
    merimee_nom_batiment_historique_plus_proche = models.CharField(max_length=1024, null=True, blank=True)
    qpv_nom_quartier = models.CharField(max_length=1024, null=True, blank=True)
    radon_alea = models.CharField(max_length=1024, null=True, blank=True)
    rnc_numero_immat_principal = models.CharField(max_length=30, null=True, blank=True)
    rnc_periode_construction_max = models.CharField(max_length=1024, null=True, blank=True)
    rnc_l_annee_construction = models.CharField(max_length=1024, null=True, blank=True)
    rnc_nb_lot_garpark = models.FloatField(null=True, blank=True)
    rnc_nb_lot_tot = models.FloatField(null=True, blank=True)
    rnc_nb_log = models.FloatField(null=True, blank=True)
    rnc_nb_lot_tertiaire = models.FloatField(null=True, blank=True)
    rnc_l_nom_copro = models.CharField(max_length=1024, null=True, blank=True)
    rnc_l_siret = models.CharField(max_length=1024, null=True, blank=True)
    rnc_copro_dans_pvd = models.IntegerField(null=True, blank=True)
    rpls_rpls_open = models.IntegerField(null=True, blank=True)
    rpls_nb_classe_ener_a = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_b = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_c = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_d = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_e = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_f = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_g = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ener_nc = models.FloatField(null=True, blank=True)
    rpls_classe_ener_principale = models.CharField(max_length=1024, null=True, blank=True)
    rpls_nb_classe_ges_a = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_b = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_c = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_d = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_e = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_f = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_g = models.FloatField(null=True, blank=True)
    rpls_nb_classe_ges_nc = models.FloatField(null=True, blank=True)
    rpls_classe_ges_principale = models.CharField(max_length=1024, null=True, blank=True)
    rpls_accessible_pmr = models.IntegerField(null=True, blank=True)
    rpls_dans_qpv = models.IntegerField(null=True, blank=True)
    rpls_l_annee_construction = models.CharField(max_length=1024, null=True, blank=True)
    rpls_nb_log = models.FloatField(null=True, blank=True)
    rpls_s_log_hab = models.FloatField(null=True, blank=True)
    rpls_type_construction = models.CharField(max_length=1024, null=True, blank=True)
    usage_principal_bdnb_open = models.CharField(max_length=1024, null=True, blank=True)
    geom = models.GeometryField(srid=2154, null=True, blank=True)

    class Meta:
        db_table = 'api_bati_marseille'


# Auto_generated `LayerMapping` dictionary for bati_marseille model
bati_marseille_mapping = {
    'batiment_groupe_id': 'batiment_groupe_id',
    'code_departement_insee': 'code_departement_insee',
    's_geom_groupe': 's_geom_groupe',
    'code_iris': 'code_iris',
    'code_commune_insee': 'code_commune_insee',
    'libelle_commune_insee': 'libelle_commune_insee',
    'code_epci_insee': 'code_epci_insee',
    'contient_fictive_geom_groupe': 'contient_fictive_geom_groupe',
    'cle_interop_adr_principale_ban': 'cle_interop_adr_principale_ban',
    'libelle_adr_principale_ban': 'libelle_adr_principale_ban',
    'nb_adresse_valid_ban': 'nb_adresse_valid_ban',
    'fiabilite_cr_adr_niv_1': 'fiabilite_cr_adr_niv_1',
    'fiabilite_cr_adr_niv_2': 'fiabilite_cr_adr_niv_2',
    'argiles_alea': 'argiles_alea',
    'bdtopo_bat_l_nature': 'bdtopo_bat_l_nature',
    'bdtopo_bat_l_usage_1': 'bdtopo_bat_l_usage_1',
    'bdtopo_bat_l_usage_2': 'bdtopo_bat_l_usage_2',
    'bdtopo_bat_l_etat': 'bdtopo_bat_l_etat',
    'bdtopo_bat_hauteur_mean': 'bdtopo_bat_hauteur_mean',
    'bdtopo_bat_max_hauteur': 'bdtopo_bat_max_hauteur',
    'bdtopo_bat_altitude_sol_mean': 'bdtopo_bat_altitude_sol_mean',
    'bdtopo_equ_l_nature': 'bdtopo_equ_l_nature',
    'bdtopo_equ_l_nature_detaillee': 'bdtopo_equ_l_nature_detaillee',
    'bdtopo_equ_l_toponyme': 'bdtopo_equ_l_toponyme',
    'bdtopo_zoa_l_nature': 'bdtopo_zoa_l_nature',
    'bdtopo_zoa_l_nature_detaillee': 'bdtopo_zoa_l_nature_detaillee',
    'bdtopo_zoa_l_toponyme': 'bdtopo_zoa_l_toponyme',
    'bpe_l_type_equipement': 'bpe_l_type_equipement',
    'dpe_mix_arrete_identifiant_dpe': 'dpe_mix_arrete_identifiant_dpe',
    'dpe_mix_arrete_arrete_2021': 'dpe_mix_arrete_arrete_2021',
    'dpe_mix_arrete_type_dpe': 'dpe_mix_arrete_type_dpe',
    'dpe_mix_arrete_type_batiment_dpe': 'dpe_mix_arrete_type_batiment_dpe',
    'dpe_mix_arrete_periode_construction_dpe': 'dpe_mix_arrete_periode_construction_dpe',
    'dpe_mix_arrete_annee_construction_dpe': 'dpe_mix_arrete_annee_construction_dpe',
    'dpe_mix_arrete_version': 'dpe_mix_arrete_version',
    'dpe_mix_arrete_date_etablissement_dpe': 'dpe_mix_arrete_date_etablissement_dpe',
    'dpe_mix_arrete_date_reception_dpe': 'dpe_mix_arrete_date_reception_dpe',
    'dpe_mix_arrete_nombre_niveau_logement': 'dpe_mix_arrete_nombre_niveau_logement',
    'dpe_mix_arrete_nombre_niveau_immeuble': 'dpe_mix_arrete_nombre_niveau_immeuble',
    'dpe_mix_arrete_surface_habitable_immeuble': 'dpe_mix_arrete_surface_habitable_immeuble',
    'dpe_mix_arrete_surface_habitable_logement': 'dpe_mix_arrete_surface_habitable_logement',
    'dpe_mix_arrete_conso_5_usages_ep_m2': 'dpe_mix_arrete_conso_5_usages_ep_m2',
    'dpe_mix_arrete_conso_5_usages_ef_m2': 'dpe_mix_arrete_conso_5_usages_ef_m2',
    'dpe_mix_arrete_emission_ges_5_usages_m2': 'dpe_mix_arrete_emission_ges_5_usages_m2',
    'dpe_mix_arrete_classe_bilan_dpe': 'dpe_mix_arrete_classe_bilan_dpe',
    'dpe_mix_arrete_classe_emission_ges': 'dpe_mix_arrete_classe_emission_ges',
    'dpe_mix_arrete_classe_conso_energie_arrete_2012': 'dpe_mix_arrete_classe_conso_energie_arrete_2012',
    'dpe_mix_arrete_classe_emission_ges_arrete_2012': 'dpe_mix_arrete_classe_emission_ges_arrete_2012',
    'dpe_mix_arrete_conso_3_usages_ep_m2_arrete_2012': 'dpe_mix_arrete_conso_3_usages_ep_m2_arrete_2012',
    'dpe_mix_arrete_emission_ges_3_usages_ep_m2_arrete_2012': 'dpe_mix_arrete_emission_ges_3_usages_ep_m2_arrete_2012',
    'dpe_mix_arrete_type_installation_chauffage': 'dpe_mix_arrete_type_installation_chauffage',
    'dpe_mix_arrete_type_energie_chauffage': 'dpe_mix_arrete_type_energie_chauffage',
    'dpe_mix_arrete_type_generateur_chauffage': 'dpe_mix_arrete_type_generateur_chauffage',
    'dpe_mix_arrete_type_generateur_chauffage_anciennete': 'dpe_mix_arrete_type_generateur_chauffage_anciennete',
    'dpe_mix_arrete_type_energie_chauffage_appoint': 'dpe_mix_arrete_type_energie_chauffage_appoint',
    'dpe_mix_arrete_type_generateur_chauffage_appoint': 'dpe_mix_arrete_type_generateur_chauffage_appoint',
    'dpe_mix_arrete_type_generateur_chauffage_anciennete_appoint': 'dpe_mix_arrete_type_generateur_chauffage_anciennete_appoint',
    'dpe_mix_arrete_chauffage_solaire': 'dpe_mix_arrete_chauffage_solaire',
    'dpe_mix_arrete_nb_generateur_chauffage': 'dpe_mix_arrete_nb_generateur_chauffage',
    'dpe_mix_arrete_nb_installation_chauffage': 'dpe_mix_arrete_nb_installation_chauffage',
    'dpe_mix_arrete_type_energie_climatisation': 'dpe_mix_arrete_type_energie_climatisation',
    'dpe_mix_arrete_type_generateur_climatisation': 'dpe_mix_arrete_type_generateur_climatisation',
    'dpe_mix_arrete_type_generateur_climatisation_anciennete': 'dpe_mix_arrete_type_generateur_climatisation_anciennete',
    'dpe_mix_arrete_type_installation_ecs': 'dpe_mix_arrete_type_installation_ecs',
    'dpe_mix_arrete_type_energie_ecs': 'dpe_mix_arrete_type_energie_ecs',
    'dpe_mix_arrete_type_generateur_ecs': 'dpe_mix_arrete_type_generateur_ecs',
    'dpe_mix_arrete_type_generateur_ecs_anciennete': 'dpe_mix_arrete_type_generateur_ecs_anciennete',
    'dpe_mix_arrete_type_energie_ecs_appoint': 'dpe_mix_arrete_type_energie_ecs_appoint',
    'dpe_mix_arrete_type_generateur_ecs_appoint': 'dpe_mix_arrete_type_generateur_ecs_appoint',
    'dpe_mix_arrete_type_generateur_ecs_anciennete_appoint': 'dpe_mix_arrete_type_generateur_ecs_anciennete_appoint',
    'dpe_mix_arrete_ecs_solaire': 'dpe_mix_arrete_ecs_solaire',
    'dpe_mix_arrete_nb_generateur_ecs': 'dpe_mix_arrete_nb_generateur_ecs',
    'dpe_mix_arrete_nb_installation_ecs': 'dpe_mix_arrete_nb_installation_ecs',
    'dpe_mix_arrete_plusieurs_facade_exposee': 'dpe_mix_arrete_plusieurs_facade_exposee',
    'dpe_mix_arrete_type_ventilation': 'dpe_mix_arrete_type_ventilation',
    'dpe_mix_arrete_type_production_energie_renouvelable': 'dpe_mix_arrete_type_production_energie_renouvelable',
    'dpe_mix_arrete_type_vitrage': 'dpe_mix_arrete_type_vitrage',
    'dpe_mix_arrete_type_materiaux_menuiserie': 'dpe_mix_arrete_type_materiaux_menuiserie',
    'dpe_mix_arrete_type_gaz_lame': 'dpe_mix_arrete_type_gaz_lame',
    'dpe_mix_arrete_type_fermeture': 'dpe_mix_arrete_type_fermeture',
    'dpe_mix_arrete_epaisseur_lame': 'dpe_mix_arrete_epaisseur_lame',
    'dpe_mix_arrete_vitrage_vir': 'dpe_mix_arrete_vitrage_vir',
    'dpe_mix_arrete_surface_vitree_nord': 'dpe_mix_arrete_surface_vitree_nord',
    'dpe_mix_arrete_surface_vitree_sud': 'dpe_mix_arrete_surface_vitree_sud',
    'dpe_mix_arrete_surface_vitree_ouest': 'dpe_mix_arrete_surface_vitree_ouest',
    'dpe_mix_arrete_surface_vitree_est': 'dpe_mix_arrete_surface_vitree_est',
    'dpe_mix_arrete_surface_vitree_horizontal': 'dpe_mix_arrete_surface_vitree_horizontal',
    'dpe_mix_arrete_traversant': 'dpe_mix_arrete_traversant',
    'dpe_mix_arrete_u_baie_vitree': 'dpe_mix_arrete_u_baie_vitree',
    'dpe_mix_arrete_uw': 'dpe_mix_arrete_uw',
    'dpe_mix_arrete_facteur_solaire_baie_vitree': 'dpe_mix_arrete_facteur_solaire_baie_vitree',
    'dpe_mix_arrete_presence_balcon': 'dpe_mix_arrete_presence_balcon',
    'dpe_mix_arrete_l_orientation_baie_vitree': 'dpe_mix_arrete_l_orientation_baie_vitree',
    'dpe_mix_arrete_pourcentage_surface_baie_vitree_exterieur': 'dpe_mix_arrete_pourcentage_surface_baie_vitree_exterieur',
    'dpe_mix_arrete_type_isolation_mur_exterieur': 'dpe_mix_arrete_type_isolation_mur_exterieur',
    'dpe_mix_arrete_epaisseur_isolation_mur_exterieur_estim': 'dpe_mix_arrete_epaisseur_isolation_mur_exterieur_estim',
    'dpe_mix_arrete_materiaux_structure_mur_exterieur': 'dpe_mix_arrete_materiaux_structure_mur_exterieur',
    'dpe_mix_arrete_epaisseur_structure_mur_exterieur': 'dpe_mix_arrete_epaisseur_structure_mur_exterieur',
    'dpe_mix_arrete_surface_mur_totale': 'dpe_mix_arrete_surface_mur_totale',
    'dpe_mix_arrete_surface_mur_exterieur': 'dpe_mix_arrete_surface_mur_exterieur',
    'dpe_mix_arrete_surface_mur_deperditif': 'dpe_mix_arrete_surface_mur_deperditif',
    'dpe_mix_arrete_u_mur_exterieur': 'dpe_mix_arrete_u_mur_exterieur',
    'dpe_mix_arrete_l_local_non_chauffe_mur': 'dpe_mix_arrete_l_local_non_chauffe_mur',
    'dpe_mix_arrete_local_non_chauffe_principal_mur': 'dpe_mix_arrete_local_non_chauffe_principal_mur',
    'dpe_mix_arrete_l_orientation_mur_exterieur': 'dpe_mix_arrete_l_orientation_mur_exterieur',
    'dpe_mix_arrete_type_isolation_plancher_bas': 'dpe_mix_arrete_type_isolation_plancher_bas',
    'dpe_mix_arrete_type_plancher_bas_deperditif': 'dpe_mix_arrete_type_plancher_bas_deperditif',
    'dpe_mix_arrete_surface_plancher_bas_totale': 'dpe_mix_arrete_surface_plancher_bas_totale',
    'dpe_mix_arrete_surface_plancher_bas_deperditif': 'dpe_mix_arrete_surface_plancher_bas_deperditif',
    'dpe_mix_arrete_u_plancher_bas_final_deperditif': 'dpe_mix_arrete_u_plancher_bas_final_deperditif',
    'dpe_mix_arrete_u_plancher_bas_brut_deperditif': 'dpe_mix_arrete_u_plancher_bas_brut_deperditif',
    'dpe_mix_arrete_l_local_non_chauffe_plancher_bas': 'dpe_mix_arrete_l_local_non_chauffe_plancher_bas',
    'dpe_mix_arrete_local_non_chauffe_principal_plancher_bas': 'dpe_mix_arrete_local_non_chauffe_principal_plancher_bas',
    'dpe_mix_arrete_type_adjacence_principal_plancher_bas': 'dpe_mix_arrete_type_adjacence_principal_plancher_bas',
    'dpe_mix_arrete_type_isolation_plancher_haut': 'dpe_mix_arrete_type_isolation_plancher_haut',
    'dpe_mix_arrete_type_plancher_haut_deperditif': 'dpe_mix_arrete_type_plancher_haut_deperditif',
    'dpe_mix_arrete_surface_plancher_haut_totale': 'dpe_mix_arrete_surface_plancher_haut_totale',
    'dpe_mix_arrete_surface_plancher_haut_deperditif': 'dpe_mix_arrete_surface_plancher_haut_deperditif',
    'dpe_mix_arrete_u_plancher_haut_deperditif': 'dpe_mix_arrete_u_plancher_haut_deperditif',
    'dpe_mix_arrete_l_local_non_chauffe_plancher_haut': 'dpe_mix_arrete_l_local_non_chauffe_plancher_haut',
    'dpe_mix_arrete_local_non_chauffe_principal_plancher_haut': 'dpe_mix_arrete_local_non_chauffe_principal_plancher_haut',
    'dpe_mix_arrete_type_adjacence_principal_plancher_haut': 'dpe_mix_arrete_type_adjacence_principal_plancher_haut',
    'dpe_mix_arrete_type_porte': 'dpe_mix_arrete_type_porte',
    'dpe_mix_arrete_surface_porte': 'dpe_mix_arrete_surface_porte',
    'dpe_mix_arrete_u_porte': 'dpe_mix_arrete_u_porte',
    'dpe_mix_arrete_classe_inertie': 'dpe_mix_arrete_classe_inertie',
    'dpe_mix_arrete_deperdition_mur': 'dpe_mix_arrete_deperdition_mur',
    'dpe_mix_arrete_deperdition_baie_vitree': 'dpe_mix_arrete_deperdition_baie_vitree',
    'dpe_mix_arrete_deperdition_plancher_bas': 'dpe_mix_arrete_deperdition_plancher_bas',
    'dpe_mix_arrete_deperdition_plancher_haut': 'dpe_mix_arrete_deperdition_plancher_haut',
    'dpe_mix_arrete_deperdition_pont_thermique': 'dpe_mix_arrete_deperdition_pont_thermique',
    'dpe_mix_arrete_deperdition_porte': 'dpe_mix_arrete_deperdition_porte',
    'dpe_mix_arrete_nb_classe_bilan_dpe_a': 'dpe_mix_arrete_nb_classe_bilan_dpe_a',
    'dpe_mix_arrete_nb_classe_bilan_dpe_b': 'dpe_mix_arrete_nb_classe_bilan_dpe_b',
    'dpe_mix_arrete_nb_classe_bilan_dpe_c': 'dpe_mix_arrete_nb_classe_bilan_dpe_c',
    'dpe_mix_arrete_nb_classe_bilan_dpe_d': 'dpe_mix_arrete_nb_classe_bilan_dpe_d',
    'dpe_mix_arrete_nb_classe_bilan_dpe_e': 'dpe_mix_arrete_nb_classe_bilan_dpe_e',
    'dpe_mix_arrete_nb_classe_bilan_dpe_f': 'dpe_mix_arrete_nb_classe_bilan_dpe_f',
    'dpe_mix_arrete_nb_classe_bilan_dpe_g': 'dpe_mix_arrete_nb_classe_bilan_dpe_g',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_a': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_a',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_b': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_b',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_c': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_c',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_d': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_d',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_e': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_e',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_f': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_f',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_g': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_g',
    'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_nc': 'dpe_mix_arrete_nb_classe_conso_energie_arrete_2012_nc',
    'dvf_open_id_opendata': 'dvf_open_id_opendata',
    'dvf_open_valeur_fonciere': 'dvf_open_valeur_fonciere',
    'dvf_open_date_mutation': 'dvf_open_date_mutation',
    'dvf_open_nb_locaux_mutee_mutation': 'dvf_open_nb_locaux_mutee_mutation',
    'dvf_open_nb_maison_mutee_mutation': 'dvf_open_nb_maison_mutee_mutation',
    'dvf_open_nb_appartement_mutee_mutation': 'dvf_open_nb_appartement_mutee_mutation',
    'dvf_open_nb_dependance_mutee_mutation': 'dvf_open_nb_dependance_mutee_mutation',
    'dvf_open_nb_locaux_tertiaire_mutee_mutation': 'dvf_open_nb_locaux_tertiaire_mutee_mutation',
    'dvf_open_surface_bati_mutee_residencielle_individuelle': 'dvf_open_surface_bati_mutee_residencielle_individuelle',
    'dvf_open_surface_bati_mutee_residencielle_collective': 'dvf_open_surface_bati_mutee_residencielle_collective',
    'dvf_open_surface_bati_mutee_dependance': 'dvf_open_surface_bati_mutee_dependance',
    'dvf_open_surface_bati_mutee_tertiaire': 'dvf_open_surface_bati_mutee_tertiaire',
    'dvf_open_surface_terrain_mutee': 'dvf_open_surface_terrain_mutee',
    'dvf_open_nb_piece_principale': 'dvf_open_nb_piece_principale',
    'dvf_open_prix_m2_local': 'dvf_open_prix_m2_local',
    'dvf_open_prix_m2_terrain': 'dvf_open_prix_m2_terrain',
    'dvf_open_nb_mutation': 'dvf_open_nb_mutation',
    'dvf_open_valeur_fonciere_median': 'dvf_open_valeur_fonciere_median',
    'dvf_open_valeur_fonciere_moyenne': 'dvf_open_valeur_fonciere_moyenne',
    'dvf_open_valeur_fonciere_max': 'dvf_open_valeur_fonciere_max',
    'dvf_open_valeur_fonciere_min': 'dvf_open_valeur_fonciere_min',
    'dvf_open_prix_m2_local_median': 'dvf_open_prix_m2_local_median',
    'dvf_open_prix_m2_local_moyen': 'dvf_open_prix_m2_local_moyen',
    'dvf_open_prix_m2_local_max': 'dvf_open_prix_m2_local_max',
    'dvf_open_prix_m2_local_min': 'dvf_open_prix_m2_local_min',
    'dvf_open_prix_m2_terrain_median': 'dvf_open_prix_m2_terrain_median',
    'dvf_open_prix_m2_terrain_moyen': 'dvf_open_prix_m2_terrain_moyen',
    'dvf_open_prix_m2_terrain_max': 'dvf_open_prix_m2_terrain_max',
    'dvf_open_prix_m2_terrain_min': 'dvf_open_prix_m2_terrain_min',
    'dvf_open_nb_locaux_mutee': 'dvf_open_nb_locaux_mutee',
    'dvf_open_nb_maisons_mutee': 'dvf_open_nb_maisons_mutee',
    'dvf_open_nb_appartement_mutee': 'dvf_open_nb_appartement_mutee',
    'dvf_open_nb_dependance_mutee': 'dvf_open_nb_dependance_mutee',
    'dvf_open_nb_locaux_tertiaire_mutee': 'dvf_open_nb_locaux_tertiaire_mutee',
    'ffo_bat_nb_niveau': 'ffo_bat_nb_niveau',
    'ffo_bat_annee_construction': 'ffo_bat_annee_construction',
    'ffo_bat_usage_niveau_1_txt': 'ffo_bat_usage_niveau_1_txt',
    'ffo_bat_mat_mur_txt': 'ffo_bat_mat_mur_txt',
    'ffo_bat_mat_toit_txt': 'ffo_bat_mat_toit_txt',
    'ffo_bat_nb_log': 'ffo_bat_nb_log',
    'fiabilite_emprise_sol': 'fiabilite_emprise_sol',
    'fiabilite_hauteur': 'fiabilite_hauteur',
    'fiabilite_adresse': 'fiabilite_adresse',
    'croisement_geospx_reussi': 'croisement_geospx_reussi',
    'hthd_nb_pdl': 'hthd_nb_pdl',
    'hthd_l_type_pdl': 'hthd_l_type_pdl',
    'hthd_l_nom_pdl': 'hthd_l_nom_pdl',
    'id_reseau': 'id_reseau',
    'id_reseau_bdnb': 'id_reseau_bdnb',
    'reseau_en_construction': 'reseau_en_construction',
    'indicateur_distance_au_reseau': 'indicateur_distance_au_reseau',
    'merimee_distance_batiment_historique_plus_proche': 'merimee_distance_batiment_historique_plus_proche',
    'merimee_nom_batiment_historique_plus_proche': 'merimee_nom_batiment_historique_plus_proche',
    'qpv_nom_quartier': 'qpv_nom_quartier',
    'radon_alea': 'radon_alea',
    'rnc_numero_immat_principal': 'rnc_numero_immat_principal',
    'rnc_periode_construction_max': 'rnc_periode_construction_max',
    'rnc_l_annee_construction': 'rnc_l_annee_construction',
    'rnc_nb_lot_garpark': 'rnc_nb_lot_garpark',
    'rnc_nb_lot_tot': 'rnc_nb_lot_tot',
    'rnc_nb_log': 'rnc_nb_log',
    'rnc_nb_lot_tertiaire': 'rnc_nb_lot_tertiaire',
    'rnc_l_nom_copro': 'rnc_l_nom_copro',
    'rnc_l_siret': 'rnc_l_siret',
    'rnc_copro_dans_pvd': 'rnc_copro_dans_pvd',
    'rpls_rpls_open': 'rpls_rpls_open',
    'rpls_nb_classe_ener_a': 'rpls_nb_classe_ener_a',
    'rpls_nb_classe_ener_b': 'rpls_nb_classe_ener_b',
    'rpls_nb_classe_ener_c': 'rpls_nb_classe_ener_c',
    'rpls_nb_classe_ener_d': 'rpls_nb_classe_ener_d',
    'rpls_nb_classe_ener_e': 'rpls_nb_classe_ener_e',
    'rpls_nb_classe_ener_f': 'rpls_nb_classe_ener_f',
    'rpls_nb_classe_ener_g': 'rpls_nb_classe_ener_g',
    'rpls_nb_classe_ener_nc': 'rpls_nb_classe_ener_nc',
    'rpls_classe_ener_principale': 'rpls_classe_ener_principale',
    'rpls_nb_classe_ges_a': 'rpls_nb_classe_ges_a',
    'rpls_nb_classe_ges_b': 'rpls_nb_classe_ges_b',
    'rpls_nb_classe_ges_c': 'rpls_nb_classe_ges_c',
    'rpls_nb_classe_ges_d': 'rpls_nb_classe_ges_d',
    'rpls_nb_classe_ges_e': 'rpls_nb_classe_ges_e',
    'rpls_nb_classe_ges_f': 'rpls_nb_classe_ges_f',
    'rpls_nb_classe_ges_g': 'rpls_nb_classe_ges_g',
    'rpls_nb_classe_ges_nc': 'rpls_nb_classe_ges_nc',
    'rpls_classe_ges_principale': 'rpls_classe_ges_principale',
    'rpls_accessible_pmr': 'rpls_accessible_pmr',
    'rpls_dans_qpv': 'rpls_dans_qpv',
    'rpls_l_annee_construction': 'rpls_l_annee_construction',
    'rpls_nb_log': 'rpls_nb_log',
    'rpls_s_log_hab': 'rpls_s_log_hab',
    'rpls_type_construction': 'rpls_type_construction',
    'usage_principal_bdnb_open': 'usage_principal_bdnb_open',
    'geom': 'MULTIPOLYGON',
}


class bati_overpass(models.Model):
    full_id = models.CharField(max_length=255, blank=True, primary_key=True)
    addr_city = models.CharField(max_length=255, null=True, blank=True)
    geom = models.GeometryField(srid=4326)
    school_fr = models.CharField(max_length=255, null=True, blank=True)
    amenity = models.CharField(max_length=255, null=True, blank=True)
    geom = models.MultiPolygonField(srid=2154)

    class Meta:
        db_table = 'api_bati_overpass'


# Auto_generated `LayerMapping` dictionary for bati_overpass model
bati_overpass_mapping = {
    'full_id': 'full_id',
    'addr_city': 'addr:city',
    'geom': 'MULTIPOLYGON',
    'amenity': 'amenity',
    'school_fr': 'school:FR'
}


class zone_inondable(models.Model):
    fid = models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='FID')
    id_map = models.FloatField(null=True, blank=True)
    id_zone = models.CharField(max_length=255, null=True, blank=True)
    id_gaspar = models.CharField(null=True, max_length=255, blank=True)
    nom = models.CharField(max_length=255, null=True, blank=True)
    codezone = models.CharField(max_length=255, null=True, blank=True)
    typereg = models.CharField(max_length=255, null=True, blank=True)
    soumisalea = models.CharField(max_length=255, null=True, blank=True)
    nomfic = models.CharField(max_length=255, null=True, blank=True)
    urlfic = models.CharField(max_length=255, null=True, blank=True)
    srce_geom = models.CharField(max_length=255, null=True, blank=True)
    srce_annee = models.CharField(max_length=255, null=True, blank=True)
    precision = models.CharField(max_length=255, null=True, blank=True)
    geom = models.MultiPolygonField(srid=2154)

    class Meta:
        db_table = 'api_zone_inondable'


# Auto-generated `LayerMapping` dictionary for zone_inondable model
zone_inondable_mapping = {
    'id_map': 'id_map',
    'id_zone': 'id_zone',
    'id_gaspar': 'id_gaspar',
    'nom': 'nom',
    'codezone': 'codezone',
    'typereg': 'typereg',
    'soumisalea': 'soumisalea',
    'nomfic': 'nomfic',
    'urlfic': 'urlfic',
    'srce_geom': 'srce_geom',
    'srce_annee': 'srce_annee',
    'precision': 'precision',
    'geom': 'MULTIPOLYGON',
}


class railway_station(models.Model):
    fid = models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='FID')
    railway = models.CharField(max_length=255, null=True, blank=True)
    subway = models.CharField(max_length=255, null=True, blank=True)
    station = models.CharField(max_length=255, null=True, blank=True)
    entrance = models.CharField(max_length=255, null=True, blank=True)
    official_name = models.CharField(max_length=255, null=True, blank=True)
    geom = models.PointField(srid=2154)

    class Meta:
        db_table = 'api_railway_station'


# Auto-generated `LayerMapping` dictionary for railway_station model
railway_station_mapping = {
    'railway': 'railway',
    'subway': 'subway',
    'station': 'station',
    'entrance': 'entrance',
    'official_name': 'official_name',
    'geom': 'POINT',
}