import pandas as pd
import pytest

from src.analytics.compare import relative_performance, summary_table


def make_prices():
    dates = pd.date_range("2026-01-05", periods=3, freq="B")
    return pd.DataFrame(
        {
            "^GSPC": [100.0, 105.0, 110.0],
            "MSFT": [200.0, 220.0, 260.0],
            "TSLA": [50.0, 40.0, 45.0],
        },
        index=dates,
    )


def test_relative_performance():
    gap = relative_performance(make_prices(), "^GSPC")

    assert list(gap.index) == ["MSFT", "TSLA"]
    assert gap["MSFT"] == pytest.approx(20.0)
    assert gap["TSLA"] == pytest.approx(-20.0)


def test_summary_table():
    table = summary_table(make_prices(), "^GSPC")

    assert table.loc["^GSPC", "performance_pct"] == pytest.approx(10.0)
    assert table.loc["^GSPC", "ecart_indice_pp"] == pytest.approx(0.0)
    assert table.loc["MSFT", "performance_pct"] == pytest.approx(30.0)


def test_sub_period():
    gap = relative_performance(make_prices(), "^GSPC", start="2026-01-06", end="2026-01-07")

    assert gap["TSLA"] == pytest.approx((45 / 40 - 110 / 105) * 100)
