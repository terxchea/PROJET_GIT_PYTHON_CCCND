import pytest

from src.analytics.periods import select_period
from src.app.callbacks import update_page
from src.data.source import load_sample


def test_select_period():
    prices = load_sample()
    assert str(select_period(prices, "3M").index[0].date()) == "2026-09-24"
    assert len(select_period(prices, "1A")) == len(prices)


def test_base_100_recalculee():
    figure, cartes = update_page(load_sample(), "3M", "Base 100")
    assert [courbe.y[0] for courbe in figure.data] == pytest.approx([100, 100, 100])
    assert "-3.55 %" in str(cartes[0])


def test_rendement_cumule():
    figure, _ = update_page(load_sample(), "3M", "Rendement cumulé (%)")
    assert [courbe.y[0] for courbe in figure.data] == pytest.approx([0, 0, 0])
    assert figure.data[0].y[-1] == pytest.approx(-3.55, abs=0.01)
