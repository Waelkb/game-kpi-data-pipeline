# Game KPI Data Pipeline Dashboard

Petit projet de pipeline de données orienté jeux vidéo, pensé pour un CV GitHub.

## Idée
Le projet récupère des données depuis une API REST publique de jeux vidéo / deals, les nettoie, les transforme, les stocke dans une base SQLite, puis les affiche dans un tableau de bord Streamlit avec des KPI simples.

## Stack
- Python
- Requests
- Pandas
- SQLite
- Streamlit

## Fonctionnalités
- extraction de données depuis une API REST publique
- nettoyage et transformation des données
- calcul de KPI
- stockage dans SQLite
- tableau de bord simple et navigable
- mode `sample` si l'API n'est pas disponible

## Structure
```text
src/
  extract.py
  transform.py
  load.py
  dashboard.py
  run_pipeline.py
  utils.py
requirements.txt
data/
  sample_deals.json
  game_deals.db
```

## Installation
```bash
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
pip install -r requirements.txt
```

Sur Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Exécuter le pipeline
Mode API:
```bash
python src/run_pipeline.py
```

Mode sample:
```bash
python src/run_pipeline.py --use-sample
```

## Lancer le dashboard
```bash
streamlit run src/dashboard.py
```

## KPI affichés
- nombre total d'offres
- prix moyen
- économie moyenne
- top jeux par note
- top deals par économie
- répartition par magasin

## Ce que ce projet montre
- construction d'un pipeline ETL simple
- intégration d'API REST
- transformation et validation de données
- stockage et requêtes SQL
- visualisation de KPI pour des parties prenantes

## Idée de texte pour le CV
- Construction d'un pipeline de données en Python pour collecter, transformer et stocker des données de jeux vidéo issues d'une API REST.
- Création d'un tableau de bord Streamlit pour visualiser des KPI tels que le prix moyen, les économies moyennes et les meilleures offres.
- Mise en place d'un flux reproductible avec nettoyage des données, validation, stockage SQLite et documentation du projet.
