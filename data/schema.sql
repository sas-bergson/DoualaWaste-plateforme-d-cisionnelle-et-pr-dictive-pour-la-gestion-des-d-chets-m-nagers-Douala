CREATE TABLE collecte (
  tournee_id VARCHAR PRIMARY KEY,
  vehicule_id VARCHAR,
  bac_id VARCHAR,
  date_heure TIMESTAMP,
  latitude DOUBLE,
  longitude DOUBLE,
  poids_kg DOUBLE,
  quartier VARCHAR
);

CREATE TABLE remplissage (
  mesure_id VARCHAR PRIMARY KEY,
  bac_id VARCHAR,
  date_heure TIMESTAMP,
  niveau_pct DOUBLE,
  batterie_pct DOUBLE
);
