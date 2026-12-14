# DoualaWaste — Dépôt du cours « Business Intelligence et Big Data »

[![Course](https://img.shields.io/badge/Course-Master%20Recherche-blue?style=flat-square&logo=graduation-cap)](https://github.com)
[![Level](https://img.shields.io/badge/Level-M1%2FM2-green?style=flat-square)](https://github.com)
[![ECTS](https://img.shields.io/badge/ECTS-5-orange?style=flat-square)](https://github.com)
[![Duration](https://img.shields.io/badge/Duration-25h%20présentiel-yellow?style=flat-square)](https://github.com)
[![Language](https://img.shields.io/badge/Language-FR%2FEN-lightgrey?style=flat-square)](https://github.com)
[![License](https://img.shields.io/badge/License-MIT-brightgreen?style=flat-square)](LICENSE)
[![PRs](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square&logo=github)](https://github.com)
[![Made with](https://img.shields.io/badge/Made%20with-Markdown%20%2B%20Git-red?style=flat-square&logo=markdown)](https://github.com)

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/4/42/Route_pollu%C3%A9e.jpg"
       alt="Chemin envahi par les déchets ménagers à Douala"
       width="600" />
</p>

<p align="center">
  <em>Illustration : chemin envahi par les déchets ménagers à Douala (Wikimedia Commons, CC BY-SA 4.0).</em>
</p>

---

## Sommaire

- [À propos du cours](#à-propos-du-cours)
- [Le projet intégrateur DoualaWaste](#le-projet-intégrateur-doualawaste)
- [Objectifs pédagogiques](#objectifs-pédagogiques)
- [Structure du dépôt](#structure-du-dépôt)
- [Workflow étudiant](#workflow-étudiant)
- [Outils et technologies](#outils-et-technologies)
- [Calendrier du projet](#calendrier-du-projet)
- [Évaluation](#évaluation)
- [Labels GitHub du dépôt](#labels-github-du-dépôt)
- [Séances du cours](#séances-du-cours)
- [Ressources et bibliographie](#ressources-et-bibliographie)
- [Contribuer](#contribuer)
- [Licence](#licence)
- [Contact](#contact)

---

## À propos du cours

Ce dépôt héberge le matériel pédagogique du cours **« Business Intelligence et Big Data »** dispensé en Master Recherche. Le cours adopte une pédagogie de **classe inversée** articulée autour d’un **projet intégrateur unique** : la conception d’une plateforme décisionnelle et prédictive pour la gestion des déchets ménagers de la ville de Douala (Cameroun).

| Élément | Détail |
|---|---|
| **Niveau** | Master Recherche (M1 ou M2) |
| **Volume présentiel** | 25 h (10 séances de 2 h 30) |
| **Travail étudiant** | ≈ 100 h hors classe |
| **Crédits** | 5 ECTS |
| **Modalité** | Classe inversée, pédagogie par projet, séminaires critiques |
| **Évaluation** | Contrôle continu 40 % + mémoire et soutenance 60 % |
| **Langue** | Français (lectures majoritairement anglophones) |

---

## Le projet intégrateur DoualaWaste

### Contexte

Douala, capitale économique du Cameroun, fait face à une crise persistante de gestion des déchets ménagers :

- **2 700 tonnes** d’ordures ménagères produites par jour ;
- **1 800 tonnes** collectées, soit **70 %** du volume ;
- **900 tonnes** non collectées chaque jour, soit **30 %** ;
- Production passée de **231 000 tonnes en 2010** à **905 000 tonnes en 2020** ;
- Fermeture annoncée de la décharge de **PK10 fin 2027** ;
- Transition vers le site de **NGOMBÉ** (70 ha, CET en construction) ;
- Création de la **Régie de la Propreté Urbaine (RPU)** en décembre 2025 ;
- Arrivée d’un second opérateur (**Genelcam**) en janvier 2026 ;
- Budget municipal de **72 milliards FCFA** en 2025.

### Problématique

Les données existent — traces GPS des bennes, pesées, plaintes citoyennes, rapports d’exploitation, comptabilité analytique — mais elles sont **hétérogènes, incomplètes, bruitées et dispersées** entre la CUD, HYSACAM, les communes d’arrondissement, la RPU et les associations de pré-collecte.

> **Question centrale :** comment concevoir une plateforme BI/Big Data qui transforme des données municipales imparfaites en indicateurs fiables et en prédictions utiles, tout en produisant des résultats **scientifiquement validés** sur la performance des méthodes mobilisées et sur l’équité territoriale du service rendu à Douala ?

### Six axes de recherche

| Axe | Question type | Contribution attendue |
|---|---|---|
| **A** — Prévision | XGBoost vs SARIMA pour la prévision du remplissage à 24–48 h | Benchmark comparatif |
| **B** — Détection d’anomalies | Isolation Forest vs autoencodeur vs méthode statistique | Benchmark + cadre d’évaluation sans vérité terrain |
| **C** — Équité territoriale | Mesure des disparités de service | Cadre d’indicateurs robustes |
| **D** — Évaluation causale | Effet d’un changement de fréquence | Évaluation quasi-expérimentale |
| **E** — Qualité des données | Cadre de métriques de qualité | Cadre méthodologique validé |
| **F** — Optimisation | VRP exact vs métaheuristique | Comparaison de méthodes |

---

## Objectifs pédagogiques

À l’issue du cours, l’étudiant est capable de :

1. **Formuler** une question de recherche pertinente et la positionner dans la littérature.
2. **Construire** une revue de littérature structurée avec protocole explicite.
3. **Concevoir** un protocole expérimental : hypothèses, baselines, métriques, validation, tests.
4. **Architecturer** une chaîne BI/Big Data complète (ingestion, lakehouse médaillon, entrepôt, BI, analytique).
5. **Mettre en œuvre** des pipelines reproductibles et des tests de qualité automatisés.
6. **Comparer** des méthodes analytiques sur des critères explicites.
7. **Évaluer** la performance, l’explicabilité et l’équité d’un système décisionnel.
8. **Appliquer** les principes du RGPD et de la gouvernance des données.
9. **Rédiger** un mémoire scientifique et un article court.
10. **Présenter et défendre** une démarche de recherche devant un jury critique.

---

## Structure du dépôt

```
doualawaste-course/
│
├── README.md                          # Ce fichier
├── LICENSE                            # Licence MIT
├── CONTRIBUTING.md                    # Guide de contribution
├── CODE_OF_CONDUCT.md                 # Code de conduite
│
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── question.md                # Template de question
│   │   ├── bug_report.md              # Template de bug
│   │   └── jalon.md                   # Template de soumission de jalon
│   ├── PULL_REQUEST_TEMPLATE.md       # Template de PR
│   ├── labels.yml                     # Configuration des labels
│   └── workflows/
│       └── markdown-lint.yml          # CI : validation Markdown
│
├── course/                            # Matériel pédagogique
│   ├── syllabus.md                    # Descriptif complet du cours
│   ├── sessions/
│   │   ├── session-01.md              # Notes de la séance 1
│   │   ├── session-02.md              # Notes de la séance 2
│   │   ├── ...
│   │   └── session-10.md              # Notes de la séance 10
│   ├── project/
│   │   ├── project-description.md     # Descriptif complet DoualaWaste
│   │   ├── timeline.md                # Chronologie détaillée
│   │   ├── evaluation-grid.md         # Grille d'évaluation
│   │   └── jalon-templates/           # Templates des jalons J1 à J11
│   │       ├── J1-memo-problematique.md
│   │       ├── J2-revue-litterature.md
│   │       ├── ...
│   │       └── J11-soutenance.md
│   ├── methodology/
│   │   ├── research-question.md       # FINER, SMART, falsifiabilité
│   │   ├── literature-review.md       # Protocole de revue
│   │   ├── experimental-protocol.md   # Modèle de protocole
│   │   ├── reproducibility.md         # Science ouverte
│   │   └── ethics-gdpr.md             # Éthique et conformité
│   └── resources/
│       ├── glossary.md                # Glossaire
│       ├── faq.md                     # FAQ
│       └── cheat-sheet-git.md         # Aide-mémoire Git
│
├── data/                              # Jeu de données synthétique
│   ├── README.md                      # Documentation des données
│   ├── raw/                           # Données brutes simulées
│   │   ├── collecte.csv               # Tournées GPS
│   │   ├── remplissage.csv            # IoT bacs
│   │   ├── plaintes.csv               # Plaintes citoyennes
│   │   ├── tri.csv                    # Tri et valorisation
│   │   └── finances.csv               # Comptabilité analytique
│   ├── reference/                     # Tables de référence
│   │   ├── quartiers.geojson          # Référentiel territorial
│   │   ├── bacs.csv                   # Référentiel bacs
│   │   └── sites.csv                  # Sites de traitement
│   └── schema.sql                     # Schéma de la base
│
├── examples/                          # Exemples de code
│   ├── 01-ingestion/
│   │   └── ingest_batch.py
│   ├── 02-transformation/
│   │   └── dbt_project/
│   ├── 03-modeling/
│   │   ├── baseline_sarima.py
│   │   └── xgboost_forecast.py
│   └── 04-visualization/
│       └── dashboard_template.md
│
├── students/                          # Travaux des étudiants
│   ├── _template/                     # Template à copier
│   │   ├── session-01/notes.md
│   │   ├── session-02/notes.md
│   │   └── ...
│   └── [username]/                    # Un dossier par étudiant (via fork)
│       └── session-01/notes.md
│
├── docs/                              # Documentation du dépôt
│   ├── architecture.md                # Architecture technique de référence
│   ├── workflow-git.md                # Workflow Git détaillé
│   ├── evaluation-rubric.md           # Rubrique détaillée
│   └── faq-enseignant.md              # FAQ pour l'enseignant
│
└── bibliography/
    ├── references.bib                 # Bibliographie BibTeX
    └── by-axis/                       # Bibliographies par axe
        ├── axe-A-forecasting.md
        ├── axe-B-anomalies.md
        ├── axe-C-equity.md
        ├── axe-D-causal.md
        ├── axe-E-quality.md
        └── axe-F-optimization.md
```

---

## Workflow étudiant

### Étape 1 — Fork du dépôt (à faire avant la séance 1)

```bash
# 1. Forker le dépôt sur GitHub (bouton "Fork")
# 2. Cloner votre fork
git clone https://github.com/[votre-username]/doualawaste-course.git
cd doualawaste-course

# 3. Configurer votre identité Git
git config user.name "Votre Nom"
git config user.email "votre.email@example.com"

# 4. Vérifier que vous êtes sur votre fork
git remote -v
# origin doit pointer vers https://github.com/[votre-username]/doualawaste-course.git
```

### Étape 2 — Créer votre dossier personnel

```bash
mkdir -p students/[votre-username]/session-01
cp students/_template/session-01/notes.md students/[votre-username]/session-01/notes.md
```

### Étape 3 — Rédiger vos notes pendant la séance

```bash
# Éditer notes.md avec VS Code, Obsidian, etc.
code students/[votre-username]/session-01/notes.md

# Committer après chaque concept (≥ 5 commits par séance)
git add students/[votre-username]/session-01/notes.md
git commit -m "session-01: concept 1 - artefact vs contribution"
git push origin main
```

### Étape 4 — Livrer via Pull Request

```bash
# À la fin de la séance
git commit -m "session-01: notes complètes + 10 questions traitées"
git push origin main
```

Puis créer une **Pull Request** depuis votre fork vers le dépôt enseignant.

### Definition of Done (DoD) par séance

- [ ] Les 5 concepts sont traités
- [ ] Les 10 questions ont une réponse rédigée
- [ ] Chaque réponse cite au moins une source
- [ ] Au moins 5 commits atomiques visibles
- [ ] Synthèse personnelle présente
- [ ] Trois points à clarifier notés
- [ ] Grille d’auto-évaluation remplie
- [ ] Pull Request créée

---

## Outils et technologies

### Développement et versionnement

| Outil | Usage | Lien |
|---|---|---|
| **Git** | Versionnement | [git-scm.com](https://git-scm.com) |
| **GitHub** | Hébergement, PR, issues, CI | [github.com](https://github.com) |
| **VS Code** | Éditeur de code et Markdown | [code.visualstudio.com](https://code.visualstudio.com) |
| **Obsidian** | Prise de notes Markdown | [obsidian.md](https://obsidian.md) |
| **Docker** | Conteneurisation des environnements | [docker.com](https://docker.com) |

### Langages et bases de données

| Outil | Usage | Lien |
|---|---|---|
| **Python 3.11+** | Data science, scripts | [python.org](https://python.org) |
| **SQL** | Requêtage analytique | — |
| **PostgreSQL** | Entrepôt de données (option locale) | [postgresql.org](https://postgresql.org) |
| **DuckDB** | Analytics embarqué (option légère) | [duckdb.org](https://duckdb.org) |

### Ingestion, orchestration, transformation

| Outil | Usage | Lien |
|---|---|---|
| **Apache Airflow** | Orchestration des pipelines | [airflow.apache.org](https://airflow.apache.org) |
| **Apache Kafka** | Streaming (ou simulation) | [kafka.apache.org](https://kafka.apache.org) |
| **Apache Spark** | Traitement distribué | [spark.apache.org](https://spark.apache.org) |
| **dbt** | Transformations SQL versionnées | [getdbt.com](https://getdbt.com) |

### Analytics et machine learning

| Outil | Usage | Lien |
|---|---|---|
| **scikit-learn** | ML classique | [scikit-learn.org](https://scikit-learn.org) |
| **XGBoost / LightGBM** | Gradient boosting | [xgboost.readthedocs.io](https://xgboost.readthedocs.io) |
| **statsmodels** | Séries temporelles, tests | [statsmodels.org](https://statsmodels.org) |
| **Prophet** | Prévision de séries | [facebook.github.io/prophet](https://facebook.github.io/prophet) |
| **SHAP** | Explicabilité | [shap.readthedocs.io](https://shap.readthedocs.io) |
| **MLflow** | Suivi d’expériences | [mlflow.org](https://mlflow.org) |
| **DVC** | Versionnement des données | [dvc.org](https://dvc.org) |

### Business Intelligence

| Outil | Usage | Lien |
|---|---|---|
| **Power BI** | Dashboards | [powerbi.microsoft.com](https://powerbi.microsoft.com) |
| **Tableau** | Dashboards | [tableau.com](https://tableau.com) |
| **Metabase** | BI open source | [metabase.com](https://metabase.com) |

### Rédaction scientifique

| Outil | Usage | Lien |
|---|---|---|
| **LaTeX** | Rédaction du mémoire | [latex-project.org](https://latex-project.org) |
| **Pandoc** | Conversion Markdown → PDF/LaTeX | [pandoc.org](https://pandoc.org) |
| **Zotero** | Gestion bibliographique | [zotero.org](https://zotero.org) |
| **Overleaf** | Éditeur LaTeX collaboratif | [overleaf.com](https://overleaf.com) |

### Qualité et tests

| Outil | Usage | Lien |
|---|---|---|
| **Great Expectations** | Tests de qualité des données | [greatexpectations.io](https://greatexpectations.io) |
| **pytest** | Tests Python | [pytest.org](https://pytest.org) |
| **ruff / black** | Qualité de code Python | [github.com/astral-sh/ruff](https://github.com/astral-sh/ruff) |
| **markdownlint** | Lint Markdown (CI) | [github.com/DavidAnson/markdownlint](https://github.com/DavidAnson/markdownlint) |

---

## Calendrier du projet

Le projet s’étale sur **14 semaines**, avec **11 jalons de validation (J1 à J11)**.

### Vue Gantt synthétique

```
Semaine:  1  2  3  4  5  6  7  8  9 10 11 12 13 14
          ├──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┤
Phase 0   ██ ██
Phase 1      ██ ██ ██
Phase 2         ██ ██
Phase 3            ██ ██ ██
Phase 4                  ██ ██
Phase 5                     ██ ██
Phase 6                        ██ ██ ██
Phase 7                           ██ ██ ██ ██
Phase 8                                 ██ ██
Phase 9                                    ██ ██
Phase 10                                      ██ ██
```

### Tableau détaillé des phases

| Phase | Semaines | Activités | Livrables | Jalon |
|---|---:|---|---|---|
| **0. Cadrage recherche** | 1–2 | Contexte Douala, parties prenantes, choix de l’axe, question et hypothèses | Mémo de problématique | **J1** — Problématique validée |
| **1. Revue de littérature** | 2–4 | Protocole bibliographique, collecte, synthèse critique | Revue de littérature (15–25 p.) | **J2** — État de l’art validé |
| **2. Découverte et qualité des données** | 3–4 | Inventaire, profilage, qualité, anonymisation | Catalogue, rapport de qualité, data contracts | **J3** — Données comprises |
| **3. Architecture et ingestion** | 4–6 | Choix de stack, architecture cible, pipelines batch/streaming | Schéma d’architecture, pipelines opérationnels | **J4** — Pipeline opérationnel |
| **4. Entrepôt et modélisation** | 6–8 | Transformations, zones Bronze/Silver/Gold, modèle dimensionnel | Modèle en étoile, tests qualité | **J5** — Entrepôt prêt |
| **5. Protocole expérimental** | 7–8 | Hypothèses opérationnalisées, baselines, métriques, tests | Protocole expérimental figé | **J6** — Protocole validé |
| **6. BI et couche sémantique** | 8–10 | Définition des KPI, dashboards | Documentation des KPI, dashboards | **J7** — Démonstration BI |
| **7. Expérimentations analytiques** | 9–12 | Modèles, comparaisons, validation temporelle | Notebooks, journal d’expériences, résultats | **J8** — Résultats obtenus |
| **8. Évaluation, équité et limites** | 11–12 | Analyse de fairness, menaces à la validité | Note d’équité, discussion | **J9** — Résultats discutés |
| **9. Gouvernance et réplication** | 12–13 | Registre, matrice des rôles, dossier de réplication | Plan de gouvernance, dossier de science ouverte | **J10** — Solution gouvernée |
| **10. Rédaction et soutenance** | 13–14 | Mémoire, article court, poster, soutenance | Mémoire, article, poster, soutenance | **J11** — Soutenance |

### Jalons de validation

| Jalon | Semaine | Critère de passage | Conséquence si non validé |
|---|---|---|---|
| **J1** | 2 | Question formulée, périmètre clair, contribution identifiable | Reprise sous 7 jours ; pas de technique avant validation |
| **J2** | 4 | Protocole bibliographique, 30–50 références, synthèse critique | Complément bibliographique exigé |
| **J3** | 4 | Catalogue complet, rapport de qualité, data contracts | Non-passage à l’architecture |
| **J4** | 6 | Choix argumentés, pipelines fonctionnels | Revue d’architecture supplémentaire |
| **J5** | 8 | Granularité cohérente, KPI documentés | Correction du modèle avant expérimentation |
| **J6** | 8 | Hypothèses falsifiables, baselines ≥ 2 | **Aucune expérimentation avant figement** |
| **J7** | 10 | Chaque KPI associé à une décision et un utilisateur | Refonte de la couche sémantique |
| **J8** | 12 | Comparaison aux baselines, journal complet | Reprise des expériences |
| **J9** | 12 | Menaces identifiées, analyse d’équité | Complément d’analyse |
| **J10** | 13 | Dossier de réplication fonctionnel | Non-validation du volet science ouverte |
| **J11** | 14 | Présentation 12 min + 8 min Q&R | Note de soutenance |

---

## Évaluation

### Répartition des notes

| Composante | Pondération | Échéance |
|---|---:|---|
| Mémo de problématique (J1) | 5 % | Semaine 2 |
| Revue de littérature (J2) | 10 % | Semaine 4 |
| Catalogue, qualité, RGPD (J3) | 5 % | Semaine 4 |
| Architecture et pipelines (J4) | 5 % | Semaine 6 |
| Entrepôt et couche sémantique (J5) | 5 % | Semaine 8 |
| Protocole expérimental (J6) | 5 % | Semaine 8 |
| Participation active et revues par les pairs | 5 % | Continu |
| **Mémoire de recherche** | **30 %** | Semaine 14 |
| **Article court** | **10 %** | Semaine 14 |
| **Soutenance et démonstration** | **10 %** | Semaine 14 |
| **Dossier de réplication** | **10 %** | Semaine 14 |
| **Total** | **100 %** | |

### Critères de validation

Pour valider le cours, l’étudiant doit :

- avoir rendu **tous les jalons J1 à J6** ;
- avoir participé à **au moins 8 séances sur 10** ;
- avoir contribué de manière traçable au dépôt Git de l’équipe ;
- obtenir une moyenne pondérée ≥ 10/20, avec **aucune note inférieure à 6/20** sur le mémoire ou la soutenance.

---

## Labels GitHub du dépôt

Ce dépôt utilise un ensemble structuré de **labels** pour organiser les issues, les Pull Requests et le suivi du projet. Les labels sont configurés dans `.github/labels.yml`.

### Labels par séance

| Label | Couleur | Description |
|---|---|---|
| `session-01` | `#1d76db` | Séance 1 — Cadrage recherche |
| `session-02` | `#1d76db` | Séance 2 — Revue de littérature |
| `session-03` | `#1d76db` | Séance 3 — Données et qualité |
| `session-04` | `#1d76db` | Séance 4 — Architecture BI/Big Data |
| `session-05` | `#1d76db` | Séance 5 — Modélisation et KPI |
| `session-06` | `#1d76db` | Séance 6 — Protocole expérimental |
| `session-07` | `#1d76db` | Séance 7 — Méthodes analytiques |
| `session-08` | `#1d76db` | Séance 8 — BI et aide à la décision |
| `session-09` | `#1d76db` | Séance 9 — Éthique et équité |
| `session-10` | `#1d76db` | Séance 10 — Soutenance |

### Labels par jalon

| Label | Couleur | Description |
|---|---|---|
| `jalon-1` | `#fbca04` | J1 — Problématique |
| `jalon-2` | `#fbca04` | J2 — Revue de littérature |
| `jalon-3` | `#fbca04` | J3 — Données et qualité |
| `jalon-4` | `#fbca04` | J4 — Architecture et pipelines |
| `jalon-5` | `#fbca04` | J5 — Entrepôt et KPI |
| `jalon-6` | `#fbca04` | J6 — Protocole expérimental |
| `jalon-7` | `#fbca04` | J7 — Dashboards |
| `jalon-8` | `#fbca04` | J8 — Résultats |
| `jalon-9` | `#fbca04` | J9 — Équité et limites |
| `jalon-10` | `#fbca04` | J10 — Gouvernance et réplication |
| `jalon-11` | `#fbca04` | J11 — Soutenance |

### Labels par axe de recherche

| Label | Couleur | Description |
|---|---|---|
| `axe-A` | `#5319e7` | Axe A — Prévision |
| `axe-B` | `#5319e7` | Axe B — Détection d’anomalies |
| `axe-C` | `#5319e7` | Axe C — Équité territoriale |
| `axe-D` | `#5319e7` | Axe D — Évaluation causale |
| `axe-E` | `#5319e7` | Axe E — Qualité des données |
| `axe-F` | `#5319e7` | Axe F — Optimisation |

### Labels par type

| Label | Couleur | Description |
|---|---|---|
| `bug` | `#d73a4a` | Bug ou erreur dans le matériel |
| `question` | `#d876e3` | Question d’étudiant |
| `help-wanted` | `#008672` | Aide demandée |
| `enhancement` | `#a2eeef` | Amélioration du cours |
| `documentation` | `#0075ca` | Documentation |
| `concept` | `#c5def5` | Concept théorique |
| `methodology` | `#bfd4f2` | Méthodologie de recherche |
| `reproducibility` | `#006b75` | Reproductibilité et science ouverte |
| `ethics` | `#e99695` | Éthique et conformité |
| `gdpr` | `#e99695` | Protection des données |
| `good-first-issue` | `#7057ff` | Bonne première issue |
| `wontfix` | `#ffffff` | Ne sera pas traité |
| `duplicate` | `#cfd3d7` | Doublon |

### Labels par priorité

| Label | Couleur | Description |
|---|---|---|
| `priority-high` | `#b60205` | Priorité haute |
| `priority-medium` | `#fbca04` | Priorité moyenne |
| `priority-low` | `#0e8a16` | Priorité basse |

### Configuration `.github/labels.yml`

```yaml
- name: session-01
  color: "1d76db"
  description: "Séance 1 — Cadrage recherche"

- name: jalon-1
  color: "fbca04"
  description: "J1 — Problématique"

- name: axe-A
  color: "5319e7"
  description: "Axe A — Prévision"

- name: bug
  color: "d73a4a"
  description: "Bug ou erreur dans le matériel"

- name: question
  color: "d876e3"
  description: "Question d'étudiant"

# ... (voir fichier complet dans .github/labels.yml)
```

---

## Séances du cours

| Séance | Thème | Jalon | Notes |
|---:|---|---|---|
| 1 | Cadrage : du besoin métier à la question de recherche | J1 | [`session-01.md`](course/sessions/session-01.md) |
| 2 | Revue de littérature et positionnement | J2 | [`session-02.md`](course/sessions/session-02.md) |
| 3 | Données, qualité et gouvernance | J3 | [`session-03.md`](course/sessions/session-03.md) |
| 4 | Architecture BI/Big Data : conception et critique | J4 | [`session-04.md`](course/sessions/session-04.md) |
| 5 | Modélisation dimensionnelle et couche sémantique | J5 | [`session-05.md`](course/sessions/session-05.md) |
| 6 | Protocole expérimental : de l’hypothèse à la preuve | J6 | [`session-06.md`](course/sessions/session-06.md) |
| 7 | Méthodes analytiques avancées : atelier comparatif | J7 | [`session-07.md`](course/sessions/session-07.md) |
| 8 | BI, dashboards et aide à la décision | J8 | [`session-08.md`](course/sessions/session-08.md) |
| 9 | Éthique, équité, causalité et limites | J9 | [`session-09.md`](course/sessions/session-09.md) |
| 10 | Mini-conférence et soutenance | J10–J11 | [`session-10.md`](course/sessions/session-10.md) |

---

## Ressources et bibliographie

### Ouvrages de référence

- **Kleppmann, M. (2017).** *Designing Data-Intensive Applications*. O’Reilly.
- **Kimball, R. & Ross, M. (2013).** *The Data Warehouse Toolkit* (3e éd.). Wiley.
- **Hyndman, R. J. & Athanasopoulos, G. (2021).** *Forecasting: Principles and Practice* (3e éd.). OTexts.
- **Shadish, W. R., Cook, T. D. & Campbell, D. T. (2002).** *Experimental and Quasi-Experimental Designs*. Houghton Mifflin.
- **Wieringa, R. J. (2014).** *Design Science Methodology for Information Systems and Software Engineering*. Springer.
- **Few, S. (2013).** *Information Dashboard Design* (2e éd.). Analytics Press.
- **DAMA International (2017).** *DMBOK 2* — Data Management Body of Knowledge.

### Articles fondateurs

- **Hevner, A. R., March, S. T., Park, J. & Ram, S. (2004).** Design science in information systems research. *MIS Quarterly*, 28(1), 75–105.
- **Peffers, K., Tuunanen, T., Rothenberger, M. A. & Chatterjee, S. (2007).** A design science research methodology for information systems research. *Journal of Management Information Systems*, 24(3), 45–77.
- **Armbrust, M. et al. (2021).** Lakehouse: A new generation of open platforms. *CIDR*.
- **Chen, T. & Guestrin, C. (2016).** XGBoost: A scalable tree boosting system. *KDD*.
- **Bergmeir, C. & Benítez, J. M. (2012).** On the use of cross-validation for time series predictor evaluation. *Information Sciences*, 191, 192–213.
- **Barocas, S. & Selbst, A. D. (2016).** Big data’s disparate impact. *California Law Review*, 104, 671–732.
- **Athey, S. & Imbens, G. W. (2017).** The state of applied econometrics: Causality and policy evaluation. *Journal of Economic Perspectives*, 31(2), 3–32.

### Bibliographie complète

Voir [`bibliography/references.bib`](bibliography/references.bib) et les bibliographies par axe dans [`bibliography/by-axis/`](bibliography/by-axis/).

---

## Contribuer

Les contributions sont **bienvenues** sous forme de :

- **Pull Requests** pour corriger ou améliorer le matériel pédagogique ;
- **Issues** pour signaler un bug, poser une question, proposer une amélioration ;
- **Discussions GitHub** pour les échanges ouverts.

Voir [`CONTRIBUTING.md`](CONTRIBUTING.md) pour les guidelines détaillées.

### Convention de nommage des commits

```
session-XX: <concept> - <description courte>
jalon-YY: <livrable> - <statut>
fix: <correction>
docs: <documentation>
```

Exemples :

```
session-01: concept 1 - artefact vs contribution
jalon-01: memo-problematique - premiere version
fix: correction coquille session-03
docs: ajout glossaire DSR
```

### Convention de nommage des branches

```
student/[username]/session-XX
student/[username]/jalon-YY
teacher/session-XX-draft
```

---

## Licence

Ce dépôt est distribué sous licence **MIT**. Voir [`LICENSE`](LICENSE) pour plus de détails.

Les images utilisées proviennent de Wikimedia Commons et conservent leur licence d’origine (CC BY-SA 4.0 pour l’image principale).

---

## Contact

- **Enseignant responsable** : [Nom de l’enseignant](mailto:enseignant@universite.edu)
- **Dépôt GitHub** : [github.com/[enseignant]/doualawaste-course](https://github.com)
- **Discussions** : [github.com/[enseignant]/doualawaste-course/discussions](https://github.com)
- **Issues** : [github.com/[enseignant]/doualawaste-course/issues](https://github.com)

---

<p align="center">
  <strong>DoualaWaste</strong> — <em>Produire une preuve, pas seulement une solution.</em>
</p>

<p align="center">
  <a href="https://github.com/[enseignant]/doualawaste-course">⭐ Star le dépôt</a> ·
  <a href="https://github.com/[enseignant]/doualawaste-course/fork">🍴 Fork le dépôt</a> ·
  <a href="https://github.com/[enseignant]/doualawaste-course/issues">🐛 Signaler un bug</a>
</p>
