"""Charge les prix et prépare le message à afficher en cas de problème."""

import pandas as pd

from src.data.loader import load_prices

MIN_POINTS = 200


def get_prices(loader=load_prices) -> tuple[pd.DataFrame | None, str | None]:
    """Renvoie (prix, None) si tout va bien, sinon (None, message)."""
    try:
        prices = loader()
    except ValueError as error:
        return None, str(error)
    except Exception:
        return None, "Impossible de contacter Yahoo Finance. Vérifiez la connexion internet."

    days = len(prices.dropna())
    if days < MIN_POINTS:
        return None, f"Pas assez de données : {days} jours communs (minimum {MIN_POINTS})."
    return prices, None
