import pandas as pd
import pytest

from src.data.loader import TICKERS, normalize


def fausses_donnees():
    """Imite la réponse de Yahoo, sans internet."""
    dates = pd.to_datetime(["2026-01-06", "2026-01-05"])
    colonnes = pd.MultiIndex.from_product([["Close", "Open"], ["MSFT", "TSLA", "^GSPC"]])
    return pd.DataFrame([[2, 3, 4, 0, 0, 0], [1, 2, 3, 0, 0, 0]], index=dates, columns=colonnes)


def test_tableau_propre():
    prix = normalize(fausses_donnees())
    assert list(prix.columns) == TICKERS
    assert prix.index.name == "date"
    assert prix.index.is_monotonic_increasing
    assert prix["MSFT"].tolist() == [1.0, 2.0]


def test_action_manquante():
    brut = fausses_donnees()
    brut[("Close", "TSLA")] = float("nan")
    with pytest.raises(ValueError, match="TSLA"):
        normalize(brut)


def test_aucune_donnee():
    with pytest.raises(ValueError):
        normalize(pd.DataFrame())
