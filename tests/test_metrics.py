import pandas as pd
import pytest

from src.analytics.metrics import cumulative_performance, daily_returns, rebase_100


def exemple():
    return pd.DataFrame({"A": [100, 110, 99], "B": [50, 55, 60]})


def test_daily_returns():
    resultat = daily_returns(exemple())
    assert resultat["A"].iloc[1] == pytest.approx(0.10)
    assert resultat["A"].iloc[2] == pytest.approx(-0.10)


def test_rebase_100():
    resultat = rebase_100(exemple())
    assert resultat["A"].iloc[0] == pytest.approx(100)
    assert resultat["B"].iloc[0] == pytest.approx(100)
    assert resultat["B"].iloc[2] == pytest.approx(120)


def test_cumulative_performance():
    resultat = cumulative_performance(exemple())
    assert resultat["A"].iloc[2] == pytest.approx(-0.01)


def test_tableau_de_depart_inchange():
    df = exemple()
    daily_returns(df)
    rebase_100(df)
    cumulative_performance(df)
    pd.testing.assert_frame_equal(df, exemple())
