"""Compare chaque instrument à l'indice de référence."""

import pandas as pd

from src.analytics.align import align_series
from src.analytics.metrics import cumulative_performance


def summary_table(df: pd.DataFrame, benchmark: str = "^GSPC", start=None, end=None) -> pd.DataFrame:
    """KPI par série sur la période [start, end] (bornes incluses).

    Colonnes : performance (en %) et écart à l'indice (en points de pourcentage).
    """
    prices, _ = align_series(df.loc[start:end], min_dates=2)
    performance = cumulative_performance(prices).iloc[-1] * 100
    return pd.DataFrame(
        {
            "performance_pct": performance,
            "ecart_indice_pp": performance - performance[benchmark],
        }
    )


def relative_performance(
    df: pd.DataFrame, benchmark: str = "^GSPC", start=None, end=None
) -> pd.Series:
    """Écart de performance de chaque instrument à l'indice, en points de pourcentage."""
    table = summary_table(df, benchmark, start, end)
    return table["ecart_indice_pp"].drop(benchmark)
