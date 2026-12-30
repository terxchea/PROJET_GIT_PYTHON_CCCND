"""Choisit les données : Yahoo si possible, sinon le fichier d'exemple."""

from pathlib import Path

import pandas as pd

from src.data.loader import load_prices
from src.data.messages import get_prices

SAMPLE = Path(__file__).parents[2] / "data" / "sample" / "prices.csv"


def load_sample() -> pd.DataFrame:
    """Lit les prix d'exemple (sans internet)."""
    return pd.read_csv(SAMPLE, index_col="date", parse_dates=True)


def get_data(loader=load_prices):
    """Renvoie (prix, source, message). La source est LIVE ou ÉCHANTILLON."""
    prices, message = get_prices(loader)
    if message is None:
        return prices, "LIVE", None

    sample, error = get_prices(load_sample)
    if error:
        return None, None, f"{message} Données d'exemple indisponibles."
    return sample, "ÉCHANTILLON", message
