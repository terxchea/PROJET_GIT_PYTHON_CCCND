from src.analytics.compare import summary_table
from src.app.components import kpi_cards


def test_cartes(aligned_prices):
    indice, microsoft, tesla = kpi_cards(summary_table(aligned_prices))
    assert "+3.00 %" in str(indice)
    assert "Écart" not in str(indice)
    assert "+3.00 %" in str(microsoft)
    assert "+6.67 %" in str(tesla)
    assert "+3.67 pp" in str(tesla)
