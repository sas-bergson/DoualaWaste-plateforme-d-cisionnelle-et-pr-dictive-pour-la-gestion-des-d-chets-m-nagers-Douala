# Projet intégrateur — Master Recherche « Business Intelligence et Big Data »

# « DoualaWaste : plateforme décisionnelle et prédictive pour la gestion des déchets ménagers à Douala — évaluation comparative de méthodes et cadre d’aide à la décision publique »

![Déchets ménagers à Douala — illustration du terrain de recherche](https://upload.wikimedia.org/wikipedia/commons/4/42/Route_pollu%C3%A9e.jpg)

*Illustration : chemin envahi par les déchets ménagers à Douala (Wikimedia Commons, licence CC BY-SA 4.0).*

---

## 1. Positionnement du projet : pourquoi Douala, pourquoi maintenant

### 1.1 Une crise structurelle documentée et chiffrée

Douala, capitale économique du Cameroun, fait face à une crise persistante et documentée de gestion des déchets ménagers. La ville produit **environ 2 700 tonnes d’ordures par jour**, soit un volume annuel estimé à **1 million de tonnes** [reference:0][reference:1]. L’opérateur historique HYSACAM revendique une collecte de **1 800 tonnes par jour**, soit environ **70 % du volume total** ; **900 tonnes échappent chaque jour au ramassage**, et **30 % des déchets restent non collectés** [reference:2][reference:3][reference:4]. La production est passée de **231 000 tonnes en 2010 à 905 000 tonnes en 2020**, une multiplication par près de quatre en une décennie.

La défaillance opérationnelle est reconnue par la puissance publique elle-même : le maire de Douala, Roger Mbassa Ndine, a publiquement qualifié HYSACAM de **« défaillante »** dans l’exécution de son contrat avec la Communauté Urbaine de Douala (CUD), l’entreprise ne mobilisant que **40 % de ses camions** pour assurer sa tâche dans la ville [reference:5].

### 1.2 Des décisions publiques majeures en cours, sans données consolidées

Plusieurs décisions structurantes sont engagées ou annoncées, ce qui rend le moment actuel particulièrement propice à un projet de recherche appliquée :

- **Fermeture annoncée de la décharge de PK10 (Nyalla) fin 2027**, après 23 ans de service et plus de 11 millions de tonnes traitées [reference:6][reference:7]. Le site est « déjà plein » selon le maire de Douala [reference:8].
- **Transition vers le site de NGOMBÉ**, pensé comme un « pôle industriel de traitement des déchets » avec un Centre d’Enfouissement Technique (CET) en construction et des unités de valorisation multi-filières prévues d’ici 2027 [reference:9].
- **Création de la Régie de la Propreté Urbaine (RPU)**, mise en service en décembre 2025, et **déploiement progressif des communes d’arrondissement dans la pré-collecte** depuis 2024 [reference:10][reference:11].
- **Acquisition de 80 nouveaux camions par HYSACAM** (5 milliards FCFA, avec Afriland First Bank), dont huit livrés en octobre 2025, et projet de commande de 300 camions supplémentaires [reference:12].
- **Budget municipal de 72 milliards FCFA en 2025** (en hausse de 12,5 %), avec l’assainissement et la collecte des ordures parmi les priorités [reference:13][reference:14].
- **Sélection d’un nouvel opérateur** pour concurrencer HYSACAM sur une partie de la collecte [reference:15].
- **Accords avec le Guangdong (Chine)** pour la valorisation énergétique des déchets (centrale *Waste-to-Energy* de 50 MW envisagée à PK10 et NGOMBÉ) et la modernisation des transports [reference:16].

### 1.3 Un enjeu de santé publique et de résilience climatique

La gestion des déchets à Douala n’est pas un simple problème d’esthétique urbaine. Les déchets plastiques obstruent les canaux de drainage, aggravant les inondations pendant la saison des pluies et exposant les familles vulnérables aux maladies [reference:17][reference:18]. Comme le documente la Banque africaine de développement, « lorsque les déchets solides obstruent les canaux de drainage, les fortes précipitations ont moins de voies d’écoulement à travers la ville », et « le risque d’inondation augmente, les quartiers informels sont les premiers touchés » [reference:19]. La gestion des déchets est donc un levier direct de **résilience climatique** et de **santé publique**.

### 1.4 La fenêtre d’opportunité pour un projet BI/Big Data

Le contexte offre une **fenêtre d’opportunité unique** pour un projet de recherche appliquée en Business Intelligence et Big Data :

1. **Le problème est mesurable et documenté** : tonnages, taux de collecte, défaillances opérationnelles, échéances (2027), budgets (72 Mds FCFA), investissements (5 Mds FCFA pour 80 camions).
2. **Les décisions sont en cours et exigent des données** : fermeture de PK10, ouverture de NGOMBÉ, montée en puissance de la RPU, sélection d’un nouvel opérateur, arbitrages budgétaires.
3. **Les données existent mais sont dispersées** : GPS des bennes, pesées, plaintes citoyennes, rapports d’exploitation, comptabilité analytique, données de pré-collecte — réparties entre la CUD, HYSACAM, les communes d’arrondissement, la RPU et les associations de pré-collecte.
4. **Les parties prenantes sont identifiables** : CUD, HYSACAM, RPU, communes d’arrondissement, Ministère de l’Environnement (MINEPDED), bailleurs (Banque mondiale, BAD, AFD), associations de pré-collecte, récupérateurs informels (« chiffonniers »), citoyens.

**Justification du projet :** il manque aujourd’hui à Douala un **dispositif de consolidation, de mesure et de prévision** capable de transformer ces données hétérogènes en indicateurs fiables et en prédictions utiles, tout en produisant des résultats **scientifiquement validés** sur la performance des méthodes mobilisées et sur l’équité territoriale du service rendu. C’est précisément l’objet du projet DoualaWaste.

---

## 2. Contexte, problématique et question de recherche

### 2.1 Problématique

Les données existent — traces GPS des bennes, pesées, plaintes citoyennes, rapports d’exploitation, comptabilité analytique, données de pré-collecte — mais elles sont **hétérogènes, incomplètes, bruitées et dispersées** entre la CUD, HYSACAM, les communes d’arrondissement, la RPU et les associations de pré-collecte. La collectivité ne sait ni les consolider, ni mesurer la qualité de ce qu’elle produit, ni transformer ces données en décisions défendables devant les élus et les citoyens, à l’heure où elle doit arbitrer la fermeture de PK10, l’ouverture de NGOMBÉ, la montée en puissance de la RPU et la sélection d’un nouvel opérateur.

**Problématique :** comment concevoir une plateforme BI/Big Data qui transforme des données municipales imparfaites en indicateurs fiables et en prédictions utiles, tout en produisant des résultats **scientifiquement validés** sur la performance des méthodes mobilisées et sur l’équité territoriale du service rendu à Douala ?

### 2.2 Question de recherche et axes

Chaque équipe formule **une question de recherche principale** et **deux à trois hypothèses** parmi les six axes suivants. Ce choix est validé en phase 0 et conditionne tout le protocole expérimental.

| Axe | Question de recherche | Hypothèse type |
|---|---|---|
| **A — Prévision et incertitude** | Dans quelle mesure les modèles à gradient boosting surpassent-ils les modèles statistiques classiques (SARIMA, lissage exponentiel) pour la prévision du niveau de remplissage des bacs à horizon 24–48 h, sous contrainte de dérive de concept et de données manquantes ? | Les modèles ML surpassent les baselines statistiques en MAPE, mais leur avantage s’amenuise lorsque la granularité temporelle augmente. |
| **B — Détection d’anomalies de tournées** | Quelle est la performance relative des méthodes non supervisées (Isolation Forest, autoencodeur, méthodes statistiques) pour détecter des anomalies de tournées à partir de traces GPS bruitées, en l’absence de vérité terrain complète ? | Les méthodes d’ensemble surpassent les méthodes statistiques en précision, mais souffrent d’un taux de faux positifs plus élevé. |
| **C — Équité territoriale** | Comment mesurer et documenter les disparités territoriales de service de collecte à partir de données opérationnelles imparfaites, et quels indicateurs sont robustes aux biais de déclaration des plaintes citoyennes ? | Les plaintes surestiment les inégalités dans les quartiers à faible littératie numérique ; les données de remplissage IoT corrigent partiellement ce biais. |
| **D — Évaluation causale** | Quel est l’effet d’un changement de fréquence de collecte sur le taux de débordement ? Approche quasi-expérimentale par différence-de-différences sur les quartiers pilotes. | L’effet est significatif mais hétérogène selon la densité d’habitat. |
| **E — Qualité et gouvernance des données** | Peut-on formaliser un cadre de métriques de qualité adapté aux données municipales de déchets de Douala, et démontrer empiriquement son utilité pour la fiabilité des KPI ? | Un score de qualité composite corrèle avec la variance des KPI produites. |
| **F — Optimisation** | Comparer une approche VRP exacte et une métaheuristique pour la replanification des tournées sous contrainte de capacité et de fenêtres temporelles, dans le contexte des centres de transfert de Youpwe et des plateformes de regroupement en construction. | La métaheuristique offre un compromis acceptable entre qualité de solution et temps de calcul pour des instances de taille réelle. |

---

## 3. Objectifs

### 3.1 Objectifs de recherche

- Formuler une question de recherche pertinente et la situer dans la littérature.
- Construire un état de l’art structuré (30 à 50 références) sur la thématique retenue.
- Concevoir un protocole expérimental explicite : hypothèses, variables, baselines, métriques, protocole de validation, tests statistiques.
- Produire des résultats comparatifs reproductibles et en discuter les menaces à la validité.
- Formuler une contribution identifiable : benchmark, cadre méthodologique, évaluation d’équité ou évaluation causale.

### 3.2 Objectifs techniques

- Concevoir une architecture BI/Big Data de bout en bout (ingestion batch et streaming, lakehouse médaillon, entrepôt dimensionnel, couche sémantique, BI, analytique avancée).
- Mettre en œuvre des pipelines d’ingestion et de transformation orchestrés et versionnés.
- Construire un entrepôt de données avec tests de qualité automatisés.
- Produire des dashboards orientés décision et une couche sémantique documentée.
- Entraîner, évaluer et comparer des modèles analytiques dans un cadre reproductible.
- Documenter la gouvernance, la sécurité et la conformité.

### 3.3 Objectifs pédagogiques

L’étudiant doit être capable de :

- distinguer prédiction, explication et prescription, et choisir la démarche adaptée ;
- justifier un choix technique par des arguments théoriques **et** empiriques ;
- identifier les limites des données et leur impact sur les conclusions ;
- distinguer corrélation et causalité ;
- analyser les biais et l’équité d’un système décisionnel ;
- rédiger un mémoire scientifique et un article court ;
- présenter et défendre une démarche de recherche devant un jury critique.

---

## 4. Périmètre et données

### 4.1 Périmètre de la V1

- **Territoire :** 3 quartiers pilotes de Douala, choisis pour leur hétérogénéité (densité, typologie d’habitat, niveau de plainte) — par exemple **Makèpè Maturité, Makèpè Missokè et un quartier de la zone de NGOMBÉ** ou un quartier desservi par le centre de transfert de **Youpwe**. Le choix exact est arrêté en phase 0 en fonction de la disponibilité des données.
- **Profondeur historique :** 12 à 24 mois.
- **Flux temps réel :** un flux IoT simulé de niveau de remplissage (pas de 1 h à 6 h) sur un sous-ensemble de bacs.
- **Données synthétiques ou open data**, anonymisées ; aucune donnée personnelle réelle.
- **Stack locale ou cloud académique** ; pas de dépendance à un service payant.

### 4.2 Sources de données

| Domaine | Données | Format / volume indicatif |
|---|---|---|
| Collecte opérationnelle | Tournées GPS, horodatage, pesées embarquées, kilométrage, carburant, centres de transfert (Youpwe) | Batch quotidien |
| Conteneurs (IoT simulé) | Niveau de remplissage, température, géolocalisation | Série temporelle par bac |
| Référentiel territorial | Quartiers, zones de pré-collecte, densité, typologie d’habitat, points de collecte, sites de traitement (PK10, NGOMBÉ) | Tables de référence |
| Plaintes citoyennes | Date, quartier, motif, canal, statut | Logs semi-structurés |
| Tri et valorisation | Tonnages par flux, taux d’impuretés, refus de tri, données des récupérateurs informels | Rapports mensuels |
| Données financières | Coût des prestataires, amortissement des bacs, redevance, budget CUD (72 Mds FCFA en 2025) | Comptabilité analytique |
| Contexte | Météo (pluies, saisonnalité), jours fériés, événements locaux, données d’inondation | API open data ou fichier statique |

### 4.3 KPI de référence

Coût par tonne collectée, km par tonne, taux de remplissage moyen, taux de bacs débordés, délai moyen de traitement des plaintes, écart inter-quartiers, taux de captation des recyclables, MAPE de prévision, taux de faux positifs d’anomalies, taux de couverture de la collecte (rappel : 70 % à Douala), délai de transfert vers NGOMBÉ.

---

## 5. Cadre théorique et concepts mobilisés

### 5.1 Méthodologie de la recherche
Épistémologie des sciences de gestion et des données ; formulation de question de recherche et d’hypothèses ; design expérimental ; validité interne, externe et de construit ; menaces à la validité ; revue de littérature systématique ; science ouverte et reproductibilité ; rédaction scientifique (IMRaD) ; éthique de la recherche.

### 5.2 Statistique et apprentissage automatique
Compromis biais-variance ; validation croisée temporelle et backtesting ; SARIMA, lissage exponentiel, Prophet, gradient boosting, LSTM ; prévision probabiliste et quantification de l’incertitude ; dérive de concept ; détection d’anomalies (Isolation Forest, autoencodeurs) ; clustering et validation interne ; modèles spatio-temporels et autocorrélation spatiale ; inférence causale (différence-de-différences, contrôle synthétique) ; fairness et explicabilité (SHAP, LIME) ; tests d’hypothèses, intervalles de confiance, corrections pour tests multiples.

### 5.3 Big Data et ingénierie des données
Architectures Lambda, Kappa, lakehouse, médaillon ; traitement distribué et optimisation Spark ; streaming (Kafka, watermarks, exactly-once) ; modélisation dimensionnelle et NoSQL ; qualité des données et data contracts ; gouvernance (DMBOK, lineage, MDM) ; MLOps et reproductibilité (Git, Docker, DVC, MLflow) ; complexité algorithmique et coût énergétique.

### 5.4 BI et aide à la décision
Couche sémantique et cohérence des KPI ; OLAP et granularité ; conception de dashboards orientés décision ; théories de la décision et biais cognitifs ; évaluation de l’adoption et de l’impact décisionnel.

### 5.5 Domaine et recherche opérationnelle
Logistique des déchets ; Vehicle Routing Problem et variantes ; programmation linéaire en nombres entiers ; métaheuristiques ; simulation et jumeau numérique ; économie circulaire et tarification incitative ; IoT et fiabilité des capteurs ; spécificités des villes à forte croissance démographique et à infrastructures contraintes.

### 5.6 Éthique, droit et société
Protection des données personnelles (RGPD et cadre camerounais applicable) ; équité territoriale ; transparence algorithmique et accountability ; limites de la quantification et biais de représentation des plaintes ; enjeux de santé publique et de résilience climatique.

---

## 6. Méthodologie du projet

Le projet combine **trois cadres complémentaires**, chacun ayant un rôle précis :

- **CRISP-DM** structure la démarche analytique : compréhension métier, compréhension des données, préparation, modélisation, évaluation, déploiement.
- **Scrum adapté à la recherche** structure le pilotage : backlog, sprints de deux semaines, revues, rétrospectives, definition of done incluant la reproductibilité.
- **DMBOK** structure la gouvernance : qualité, catalogue, sécurité, conformité.

### Principes directeurs

1. **Question de recherche d’abord** : aucun développement technique avant validation du mémo de problématique.
2. **Protocole avant expérimentation** : le protocole expérimental est figé avant l’entraînement des modèles.
3. **Reproductibilité par défaut** : seeds, versions des données, environnements, journal d’expériences.
4. **Baselines obligatoires** : toute méthode avancée est comparée à au moins deux baselines.
5. **Discussion des limites** : chaque résultat est accompagné de ses menaces à la validité.
6. **Éthique intégrée** : l’analyse d’équité et de conformité n’est pas un livrable tardif mais une dimension transversale.

### Organisation des équipes

Équipes de 4 à 5 étudiants, avec rôles explicites et traçabilité des contributions : référent recherche (Product Owner), Data Engineer, Data Analyst / BI, Data Scientist, référent gouvernance et éthique. Les rôles tournent à mi-parcours pour favoriser l’apprentissage croisé.

---

## 7. Architecture technique de référence

Architecture de type **médaillon**, adaptée au contexte de Douala :

1. **Ingestion batch** : exports GPS, pesées, plaintes, données financières, données de pré-collecte.
2. **Ingestion streaming simulée** : messages IoT de remplissage et de température.
3. **Zone Bronze** : données brutes horodatées, sans transformation.
4. **Zone Silver** : nettoyage, déduplication, géocodage, jointure au référentiel territorial, indicateurs élémentaires.
5. **Zone Gold** : tables agrégées prêtes pour la BI et les modèles — `fait_collecte`, `fait_remplissage_bac`, `fait_plainte`, dimensions `quartier`, `temps`, `type_flux`, `site_traitement`.
6. **Couche sémantique** : définitions uniques des KPI, propriétaires, granularité.
7. **Couche BI** : dashboards opérationnels et décisionnels.
8. **Couche analytique** : modèles de prévision, détection d’anomalies, segmentation, scoring.
9. **Couche gouvernance** : catalogue, lineage, qualité, droits, registre de protection des données.

La stack est choisie et **justifiée** par les étudiants (volume, vélocité, budget, compétences), pas imposée.

---

## 8. Chronologie, étapes de validation et livrables attendus

### 8.1 Vue synthétique sur 14 semaines

| Phase | Semaines | Activités principales | Livrables | Jalon / validation |
|---|---:|---|---|---|
| **0. Cadrage recherche** | 1–2 | Contexte Douala, parties prenantes, revue exploratoire, choix de l’axe, question et hypothèses, périmètre | Mémo de problématique (2–3 p.), cartographie des parties prenantes, backlog initial, choix de l’axe | **J1 — Problématique validée** (revue écrite de l’enseignant sous 7 jours) |
| **1. Revue de littérature** | 2–4 | Protocole bibliographique, collecte, synthèse critique, positionnement | Revue de littérature structurée (15–25 p.), matrice de synthèse, positionnement de la contribution | **J2 — État de l’art validé** (validation par l’enseignant et revue par les pairs) |
| **2. Découverte et qualité des données** | 3–4 | Inventaire des sources (CUD, HYSACAM, communes, RPU), profilage, qualité, anonymisation, dictionnaire | Catalogue de données, rapport de qualité, dictionnaire, data contracts | **J3 — Données comprises** (revue croisée des rapports de profilage) |
| **3. Architecture et ingestion** | 4–6 | Choix de stack justifié, architecture cible, pipelines batch et streaming, orchestration | Schéma d’architecture, pipelines opérationnels, dépôt Git structuré | **J4 — Pipeline opérationnel** (revue d’architecture par les pairs) |
| **4. Entrepôt et modélisation** | 6–8 | Transformations, zones Bronze/Silver/Gold, modèle dimensionnel, tests de qualité | Pipeline de transformation, modèle en étoile, rapport de tests qualité | **J5 — Entrepôt prêt** (revue croisée des modèles dimensionnels) |
| **5. Protocole expérimental** | 7–8 | Hypothèses opérationnalisées, variables, baselines, métriques, validation, tests statistiques | Protocole expérimental figé (document versionné, non modifiable sans justification) | **J6 — Protocole validé** (figement en séance, signature équipe + enseignant) |
| **6. BI et couche sémantique** | 8–10 | Définition des KPI, couche sémantique, dashboards opérationnels et décisionnels | Documentation des KPI, dashboards, guide utilisateur | **J7 — Démonstration BI** (revue croisée des maquettes) |
| **7. Expérimentations analytiques** | 9–12 | Implémentation des modèles, comparaison aux baselines, validation temporelle, analyse statistique, explicabilité | Notebooks reproductibles, journal d’expériences, tableaux comparatifs, rapport de résultats | **J8 — Résultats obtenus** (revue des notebooks et du journal d’expériences) |
| **8. Évaluation, équité et limites** | 11–12 | Analyse de fairness, menaces à la validité, discussion des limites, recommandations | Note d’équité et d’éthique, section discussion du mémoire | **J9 — Résultats discutés** (atelier de critique collective) |
| **9. Gouvernance et réplication** | 12–13 | Registre de protection des données, matrice des rôles, procédure de déploiement, dossier de réplication | Plan de gouvernance, registre, dossier de science ouverte | **J10 — Solution gouvernée et réplicable** (vérification du dossier de réplication) |
| **10. Rédaction et soutenance** | 13–14 | Mémoire, article court, poster, démonstration, soutenance | Mémoire, article court (8–10 p.), poster, support et démonstration live, dépôt Git final | **J11 — Soutenance** (jury : enseignant + invité + évaluation par les pairs) |

### 8.2 Jalons de validation : ce qui est attendu à chaque étape

| Jalon | Ce qui est validé | Critère de passage | Conséquence si non validé |
|---|---|---|---|
| **J1** | Faisabilité et pertinence de la question de recherche | Question formulée, périmètre clair, contribution identifiable | Reprise du mémo sous 7 jours ; pas de développement technique avant validation |
| **J2** | Rigueur de l’état de l’art | Protocole bibliographique explicite, 30–50 références, synthèse critique | Complément bibliographique exigé avant J3 |
| **J3** | Compréhension et qualité des données | Catalogue complet, rapport de qualité, data contracts | Non-passage à l’architecture tant que la qualité n’est pas documentée |
| **J4** | Justification de l’architecture | Choix argumentés théoriquement et empiriquement, pipelines fonctionnels | Revue d’architecture supplémentaire |
| **J5** | Cohérence du modèle dimensionnel | Granularité cohérente, KPI documentés, tests de qualité | Correction du modèle avant expérimentation |
| **J6** | Rigueur du protocole | Hypothèses falsifiables, baselines ≥ 2, métriques adaptées, tests statistiques prévus | **Aucune expérimentation autorisée avant figement** |
| **J7** | Utilité décisionnelle des dashboards | Chaque KPI associé à une décision et un utilisateur | Refonte de la couche sémantique |
| **J8** | Rigueur des résultats | Comparaison aux baselines, validation temporelle, journal d’expériences complet | Reprise des expériences |
| **J9** | Discussion critique | Menaces à la validité identifiées, analyse d’équité réalisée | Complément d’analyse exigé |
| **J10** | Reproductibilité | Dossier de réplication fonctionnel (code, données, licence, procédure) | Non-validation du volet science ouverte |
| **J11** | Soutenance | Présentation de 12 min + 8 min de questions, défense argumentée | Note de soutenance |

### 8.3 Livrables consolidés

#### Livrables de recherche
1. Mémo de problématique et question de recherche.
2. Revue de littérature structurée avec protocole bibliographique.
3. Protocole expérimental figé (hypothèses, baselines, métriques, validation, tests).
4. Carnet d’expériences reproductible (MLflow/DVC, seeds, versions).
5. Rapport de résultats comparatifs avec analyse statistique.
6. Note de réflexion éthique et d’équité.
7. Mémoire de recherche.
8. Article court (8–10 pages, format conférence).
9. Poster scientifique.
10. Dossier de science ouverte : code, données anonymisées ou synthétiques, licence, procédure de réplication.

#### Livrables techniques
11. Catalogue et dictionnaire de données.
12. Rapport de qualité et de profilage.
13. Schéma d’architecture BI/Big Data justifié.
14. Pipelines d’ingestion batch et streaming.
15. Modèle dimensionnel de l’entrepôt.
16. Documentation de la couche sémantique et des KPI.
17. Dashboards opérationnels et décisionnels.
18. Modèles analytiques évalués et comparés.
19. Plan de gouvernance, registre de protection des données, matrice des rôles.
20. Documentation technique, guide utilisateur et procédure de déploiement.
21. Dépôt Git versionné avec README et procédure de réplication.

---

## 9. Évaluation

| Critère | Pondération | Ce qui est évalué |
|---|---:|---|
| Cadrage recherche et pertinence de la question | 10 % | Clarté, ancrage dans le contexte de Douala, faisabilité, positionnement |
| Revue de littérature | 15 % | Protocole, couverture, esprit critique, positionnement de la contribution |
| Protocole expérimental | 15 % | Hypothèses opérationnalisées, baselines, métriques, validation, tests |
| Architecture et pipeline data | 10 % | Justification des choix, qualité d’ingénierie, orchestration |
| Entrepôt, qualité et couche sémantique | 10 % | Modélisation, tests, cohérence des KPI |
| Résultats expérimentaux et discussion | 15 % | Rigueur, comparaison, analyse statistique, menaces à la validité |
| Éthique, équité et gouvernance | 10 % | Anonymisation, fairness, protection des données, limites |
| Reproductibilité et science ouverte | 5 % | Dossier de réplication, journal d’expériences, licence |
| Mémoire, article et soutenance | 10 % | Structure, argumentation, clarté, réponse au jury |

**Critères de passage :** question de recherche explicite ; protocole figé avant expérimentation ; au moins deux baselines ; discussion des menaces à la validité ; dossier de réplication fonctionnel.

---

## 10. Conditions de réussite et limites

Le projet est **en accord avec un Master Recherche** à trois conditions, rappelées aux étudiants dès la phase 0 :

1. **Une question de recherche explicite** remplace le cahier des charges comme point de départ.
2. **Un périmètre resserré** permet une expérimentation rigoureuse plutôt qu’une plateforme large mais superficielle.
3. **Une contribution évaluable** — benchmark, cadre méthodologique, évaluation d’équité ou évaluation causale — est identifiable et discutable.

**Limites assumées :** données synthétiques ou open data, absence de vérité terrain complète pour certaines anomalies, périmètre géographique restreint à trois quartiers, contraintes de temps. Ces limites ne sont pas des défauts du projet : elles constituent précisément **l’objet de la discussion scientifique** attendue au niveau Master Recherche.

**Opportunité contextuelle :** le contexte de Douala offre un terrain d’une richesse rare — crise documentée et chiffrée (2 700 t/j produites, 1 800 t/j collectées, 900 t/j non collectées), décisions publiques en cours (fermeture de PK10 fin 2027, ouverture de NGOMBÉ, RPU, nouvel opérateur), investissements significatifs (5 Mds FCFA pour 80 camions, budget CUD de 72 Mds FCFA en 2025), et enjeux climatiques et sanitaires liés aux inondations. Les étudiants disposent ainsi d’un **cas réel, actuel et politiquement saillant**, sans avoir à dépendre de données propriétaires sensibles.

---
