# Data Quality Monitor API

API REST dédiée au profilage et à l'analyse de la qualité des données issues de fichiers CSV.

## Présentation du projet

Data Quality Monitor est une plateforme conçue pour importer, profiler et analyser des jeux de données au format CSV.

Le backend expose une API REST permettant de gérer les datasets, de générer des profils statistiques, de détecter les anomalies de qualité, de conserver l'historique des analyses et d'exporter les rapports.

L'application est développée en Python avec FastAPI et repose sur une architecture de **monolithe modulaire**, organisée par domaines fonctionnels.

## Fonctionnalités

### Gestion des datasets
- Import de fichiers CSV.
- Stockage des fichiers importés.
- Consultation et liste des datasets.

### Profilage des données
- Identification des types de données par colonne.
- Calcul des valeurs manquantes et distinctes.
- Calcul de statistiques descriptives pour les colonnes numériques.

### Analyse de la qualité des données
- Détection des valeurs manquantes.
- Identification des lignes dupliquées.
- Détection des valeurs aberrantes numériques avec la méthode IQR.
- Calcul d'un score global de qualité.

### Rapports de qualité
- Persistance des résultats d'analyse.
- Consultation des rapports et de leur historique.
- Export des rapports au format JSON.

### Tableau de bord
- Agrégation des statistiques globales.
- Consultation des derniers datasets importés.
- Consultation des derniers rapports de qualité.
- Calcul du score moyen de qualité.

## Stack technique

| Domaine | Technologies |
|---|---|
| Langage | Python |
| API REST | FastAPI |
| Traitement des données | Pandas, NumPy |
| Validation et configuration | Pydantic, Pydantic Settings |
| ORM | SQLAlchemy |
| Base de données | PostgreSQL 16 |
| Migrations | Alembic |
| Tests | Pytest, HTTPX |
| Conteneurisation | Docker, Docker Compose |

## Architecture

Le backend adopte une architecture de **monolithe modulaire**.

Chaque module encapsule un domaine fonctionnel et ses responsabilités métier.

```text
app/
├── api/
│   └── v1/
│       ├── endpoints/
│       └── router.py
├── core/
│   ├── config.py
│   ├── database.py
│   └── csv_reader.py
├── modules/
│   ├── datasets/
│   ├── profiling/
│   ├── quality/
│   ├── reports/
│   ├── exports/
│   └── dashboard/
└── main.py

alembic/
tests/
storage/
compose.yaml
requirements.txt
```

### Principes d'architecture

- Séparation des responsabilités.
- Organisation des modules par domaine métier.
- Centralisation de la configuration et de l'infrastructure.
- Séparation des couches API, service et repository.
- Gestion de l'évolution du schéma de base de données avec Alembic.

Cette organisation facilite la maintenance et l'évolution de l'application. Les domaines fonctionnels peuvent évoluer indépendamment et, si les besoins métier ou les contraintes de scalabilité le justifient, certains modules pourront être extraits ultérieurement.

## Installation et démarrage

### Prérequis

- Python 3.12+
- Docker
- Docker Compose
- Git

### 1. Cloner le dépôt

```bash
git clone git@github.com:dgando-bit/data-quality-monitor.git
cd data-quality-monitor
```

### 2. Créer un environnement virtuel

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les variables d'environnement

```bash
cp .env.example .env
```

Modifier les paramètres de connexion à la base de données dans le fichier `.env`.

Exemple :

```dotenv
APP_NAME="Data Quality Monitor API"
APP_ENV=development
APP_DEBUG=true

DB_HOST=localhost
DB_PORT=5432
DB_NAME=quality_monitor
DB_USER=quality_user
DB_PASSWORD=your_secure_password

STORAGE_ROOT=storage/datasets
```

### 5. Démarrer PostgreSQL

```bash
docker compose up -d db
```

### 6. Appliquer les migrations

```bash
alembic upgrade head
```

### 7. Démarrer l'API

```bash
uvicorn app.main:app --reload
```

L'API est accessible à l'adresse :

`http://localhost:8000`

Documentation interactive :

- Swagger UI : `http://localhost:8000/docs`
- ReDoc : `http://localhost:8000/redoc`

## Principaux endpoints

Préfixe de l'API : `/api/v1`

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/health` | Vérification de l'état de l'API |
| POST | `/datasets/` | Import d'un dataset CSV |
| GET | `/datasets` | Liste des datasets |
| GET | `/datasets/{id}/profile` | Consultation du profil d'un dataset |
| POST | `/datasets/{id}/quality-checks` | Lancement d'une analyse qualité |
| GET | `/datasets/{id}/quality-reports` | Historique des analyses d'un dataset |
| GET | `/quality-reports/{id}` | Consultation d'un rapport |
| GET | `/quality-reports/{id}/export` | Export d'un rapport en JSON |
| GET | `/dashboard/summary` | Statistiques globales du tableau de bord |

## Analyse de la qualité des données

L'analyseur actuel couvre trois dimensions principales :

- **Complétude :** détection des valeurs manquantes.
- **Unicité :** détection des lignes dupliquées.
- **Détection d'anomalies :** identification des valeurs aberrantes numériques avec la méthode de l'écart interquartile (IQR).

Le score de qualité est un indicateur simplifié, calculé à partir du nombre d'anomalies détectées rapporté au nombre total de cellules.

Il est destiné à cette première version du projet et ne constitue pas un standard universel de mesure de la qualité des données.

## Gestion des migrations

Créer une migration :

```bash
alembic revision --autogenerate -m "description de la migration"
```

Appliquer les migrations :

```bash
alembic upgrade head
```

## Tests

Exécuter la suite de tests :

```bash
python -m pytest -v
```

## Évolutions envisagées

- [x] Import et stockage des fichiers CSV
- [x] Profilage statistique des données
- [x] Détection des problèmes de qualité
- [x] Persistance des rapports d'analyse
- [x] Statistiques du tableau de bord
- [x] Export des rapports au format JSON
- [x] Tests automatisés
- [ ] Enrichissement des règles de qualité
- [ ] API globale de consultation des rapports avec pagination et filtres
- [ ] Traitement asynchrone des fichiers volumineux
- [ ] Observabilité et déploiement en environnement de production

## Dépôt associé

Interface utilisateur : [data-quality-monitor-ui](https://github.com/dgando-bit/data-quality-monitor-ui)

## Auteur

**Destin Gando**

Software Engineering | Data Engineering | AI