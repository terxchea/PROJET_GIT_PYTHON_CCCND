from src.data.source import get_data, load_sample


def test_fichier_exemple():
    prix = load_sample()
    assert list(prix.columns) == ["^GSPC", "MSFT", "TSLA"]
    assert len(prix) >= 200


def test_yahoo_fonctionne():
    prix, source, message = get_data(load_sample)
    assert source == "LIVE"
    assert message is None


def test_yahoo_en_panne():
    def panne():
        raise ConnectionError

    prix, source, message = get_data(panne)
    assert source == "ÉCHANTILLON"
    assert len(prix) >= 200
    assert "Yahoo Finance" in message
