import pandas as pd

from src.data.messages import get_prices


def faux_prix(jours):
    return pd.DataFrame({"MSFT": [1.0] * jours, "TSLA": [2.0] * jours})


def test_tout_va_bien():
    prix, message = get_prices(lambda: faux_prix(250))
    assert len(prix) == 250
    assert message is None


def test_trop_peu_de_donnees():
    prix, message = get_prices(lambda: faux_prix(10))
    assert prix is None
    assert "10 jours" in message


def test_action_absente():
    def chargement():
        raise ValueError("Données absentes pour : TSLA")

    assert get_prices(chargement) == (None, "Données absentes pour : TSLA")


def test_pas_internet():
    def chargement():
        raise ConnectionError

    prix, message = get_prices(chargement)
    assert prix is None
    assert "Yahoo Finance" in message
