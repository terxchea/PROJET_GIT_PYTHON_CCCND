"""Petites séries fixes partagées par les tests (aucun appel réseau)."""

import numpy as np
import pandas as pd
import pytest

COLUMNS = ["^GSPC", "MSFT", "TSLA"]


def _frame(data):
    dates = pd.date_range("2026-01-05", periods=5, freq="B", name="date")
    return pd.DataFrame(data, index=dates, columns=COLUMNS)


@pytest.fixture
def aligned_prices():
    """Cinq dates, aucune valeur manquante."""
    return _frame(
        {
            "^GSPC": [100.0, 101.0, 102.0, 101.0, 103.0],
            "MSFT": [200.0, 202.0, 201.0, 204.0, 206.0],
            "TSLA": [300.0, 310.0, 305.0, 315.0, 320.0],
        }
    )


@pytest.fixture
def misaligned_prices(aligned_prices):
    """Les actifs ne commencent ni ne finissent aux mêmes dates."""
    prices = aligned_prices.copy()
    prices.iloc[0, prices.columns.get_loc("MSFT")] = np.nan
    prices.iloc[-1, prices.columns.get_loc("TSLA")] = np.nan
    return prices


@pytest.fixture
def gappy_prices(aligned_prices):
    """Un trou au milieu d'une série."""
    prices = aligned_prices.copy()
    prices.iloc[2, prices.columns.get_loc("MSFT")] = np.nan
    return prices


@pytest.fixture
def empty_prices():
    """Aucune ligne, mais les bonnes colonnes."""
    return pd.DataFrame(columns=COLUMNS, index=pd.DatetimeIndex([], name="date"), dtype=float)
