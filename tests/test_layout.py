from src.analytics.metrics import rebase_100
from src.app import main
from src.app.layout import make_figure
from src.data.source import load_sample


def test_trois_courbes(aligned_prices):
    figure = make_figure(rebase_100(aligned_prices), "Base 100")
    assert [courbe.name for courbe in figure.data] == ["^GSPC", "MSFT", "TSLA"]
    assert [courbe.y[0] for courbe in figure.data] == [100, 100, 100]


def test_page_avec_exemple(monkeypatch):
    monkeypatch.setattr(main, "get_data", lambda: (load_sample(), "ÉCHANTILLON", "Yahoo en panne"))
    page = str(main.create_app().layout)
    assert "ÉCHANTILLON" in page
    assert "Yahoo en panne" in page


def test_page_sans_donnees(monkeypatch):
    monkeypatch.setattr(main, "get_data", lambda: (None, None, "Aucune donnée"))
    page = str(main.create_app().layout)
    assert "Aucune donnée" in page
    assert "Graph" not in page
