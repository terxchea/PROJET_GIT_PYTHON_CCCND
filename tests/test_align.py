import numpy as np
import pandas as pd
import pytest

from src.analytics.align import align_series

DATES = pd.date_range("2026-01-05", periods=5, freq="B")


def make_prices():
    values = [100.0, 101.0, 102.0, 103.0, 104.0]
    return pd.DataFrame({"^GSPC": values, "MSFT": values, "TSLA": values}, index=DATES)


def test_misaligned_dates():
    prices = make_prices()
    prices.loc[DATES[0], "MSFT"] = np.nan
    prices.loc[DATES[-1], "TSLA"] = np.nan

    aligned, report = align_series(prices, min_dates=3)

    assert list(aligned.index) == list(DATES[1:4])
    assert report == {"dropped_dates": 2, "first_date": DATES[1], "last_date": DATES[3]}


def test_missing_value_in_the_middle():
    prices = make_prices()
    prices.loc[DATES[2], "MSFT"] = np.nan

    aligned, report = align_series(prices, min_dates=3)

    assert DATES[2] not in aligned.index
    assert not aligned.isna().any().any()
    assert report["dropped_dates"] == 1


def test_empty_series():
    with pytest.raises(ValueError, match="Pas assez de dates communes"):
        align_series(make_prices().iloc[0:0])
