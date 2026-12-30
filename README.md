# MarketPulse

![CI](../../actions/workflows/ci.yml/badge.svg)

Dashboard qui compare Microsoft et Tesla au S&P 500 sur un an.

> Outil pédagogique d'analyse descriptive. Ce n'est pas un conseil en investissement.

## Équipe

| Membre | Rôle principal |
|---|---|
| Teri (@terxchea) | Dépôt, CI, rendements et base 100 |
| Alexandra (@alex-dif) | Données et README |
| Yann (@yann160905) | Données d'exemple, alignement, comparaison |
| Timothé (@timothe28) | Dashboard et scripts Linux |

## Installation

Il faut Python 3.12 ou plus.

Linux :

```bash
git clone https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND.git
cd PROJET_GIT_PYTHON_CCCND
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

Windows (PowerShell) :

```powershell
git clone https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND.git
cd PROJET_GIT_PYTHON_CCCND
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Tests et qualité

```bash
ruff check .
ruff format --check .
pytest -q
```

Les tests fonctionnent sans internet.

## Données

- Source : Yahoo Finance, avec la bibliothèque `yfinance`.
- Séries : S&P 500 (`^GSPC`), Microsoft (`MSFT`), Tesla (`TSLA`).
- Période : du 24/12/2025 au 24/12/2026, en quotidien.
- Prix : clôture ajustée (`auto_adjust=True`).

Afficher les dernières valeurs :

```bash
python -c "from src.data.loader import load_prices; print(load_prices().tail())"
```

## Données d'exemple

`data/sample/prices.csv` contient un an de prix, lisible sans internet :

```bash
python -c "import pandas as pd; print(pd.read_csv('data/sample/prices.csv', index_col='date', parse_dates=True).tail())"
```

## Jours manquants

Les week-ends et jours fériés ne sont pas remplis. La comparaison garde uniquement les dates où les trois séries ont une valeur, sans interpolation.

## Limites

- Le S&P 500 est un indice de prix, sans dividendes. La comparaison avantage légèrement Microsoft.
- Le téléchargement demande une connexion internet.

## État du projet

Le dashboard est en cours de développement.

## Versions

Version rendue : `0.1.0`.

Le projet suit SemVer : `MAJEUR.MINEUR.CORRECTIF`.

- MAJEUR : changement incompatible avec la version précédente
- MINEUR : nouvelle fonctionnalité compatible
- CORRECTIF : correction de bug

Les changements sont listés dans [CHANGELOG.md](CHANGELOG.md). Pour publier : onglet **Actions > Release > Run workflow**, branche `main`.

## Documentation

- [Cahier des charges](docs/PROJECT_SCOPE.md)