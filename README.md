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
./scripts/setup.sh
```

Windows (PowerShell) :

```powershell
git clone https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND.git
cd PROJET_GIT_PYTHON_CCCND
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Lancer le dashboard

Linux :

```bash
./scripts/run_app.sh
```

Windows (PowerShell, venv activé) :

```powershell
python -m src.app.main
```

Puis ouvrir http://127.0.0.1:8050. `Ctrl+C` pour arrêter.

![Capture du dashboard](docs/screenshots/dashboard.png)

## Calculs

- Rendement journalier : `P_t / P_(t-1) - 1` (non affiché)
- Performance cumulée : `P_fin / P_début - 1`, en %
- Base 100 : `100 × P_t / P_début`
- Écart à l'indice : performance de l'action moins celle du S&P 500, en points de pourcentage

## Tests et qualité

Avec le venv activé (Linux : `source .venv/bin/activate`) :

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

## Sans internet et messages d'erreur

Si Yahoo Finance ne répond pas, le dashboard utilise `data/sample/prices.csv`. La source affichée passe de **LIVE** à **ÉCHANTILLON**, avec un message qui explique pourquoi.

Il faut au moins 200 jours communs aux trois séries. Sinon, les données sont refusées.

## Limites

- Le S&P 500 est un indice de prix, sans dividendes. La comparaison avantage légèrement Microsoft.
- Les données en direct demandent une connexion internet.

## Versions

Version rendue : `1.0.0`.

Le projet suit SemVer : `MAJEUR.MINEUR.CORRECTIF`.

- MAJEUR : changement incompatible avec la version précédente
- MINEUR : nouvelle fonctionnalité compatible
- CORRECTIF : correction de bug

Les changements sont listés dans [CHANGELOG.md](CHANGELOG.md). Pour publier : onglet **Actions > Release > Run workflow**, branche `main`.

## Documentation

- [Cahier des charges](docs/PROJECT_SCOPE.md)
- [Issues](https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND/issues?q=is%3Aissue)
- [Pull requests](https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND/pulls?q=is%3Apr)

## Qui a fait quoi

| Partie | Développé par | PR | Mergé par |
|---|---|---|---|
| Ruff, pytest, CI, rendements et base 100 | Teri | #22, #23, #25 | Alexandra |
| Cahier des charges | Teri | #24 | Alexandra |
| Données Yahoo, README, messages | Alexandra | #26, #27, #28 | Teri |
| Données d'exemple, alignement, comparaison, release | Yann | #29 à #33 | Yann |
| Plan B si Yahoo est en panne | Alexandra | #34 | Yann |
| Dashboard, scripts Linux, version | Timothé | #35 à #39 | Yann |
| README, mode hors ligne | Alexandra | #40 | Timothé |
