"""Aligne les séries de prix sur leurs dates communes."""

import pandas as pd

from src.data.messages import MIN_POINTS


def align_series(df: pd.DataFrame, min_dates: int = MIN_POINTS) -> tuple[pd.DataFrame, dict]:
    """Garde les dates où toutes les séries ont une valeur.

    Renvoie (prix alignés, rapport). Lève ValueError s'il reste
    moins de min_dates dates communes.
    """
    aligned = df.dropna()
    if len(aligned) < min_dates:
        raise ValueError(f"Pas assez de dates communes : {len(aligned)} (minimum {min_dates}).")

    report = {
        "dropped_dates": len(df) - len(aligned),
        "first_date": aligned.index.min(),
        "last_date": aligned.index.max(),
    }
    return aligned, report
