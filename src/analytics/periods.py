"""Choix de la période affichée."""

import pandas as pd

PERIODS = {"1M": 1, "3M": 3, "6M": 6, "1A": 12}


def select_period(df: pd.DataFrame, period: str) -> pd.DataFrame:
    """Garde les derniers mois du tableau."""
    start = df.index.max() - pd.DateOffset(months=PERIODS[period])
    return df.loc[start:]
