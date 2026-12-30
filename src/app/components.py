"""Cartes KPI du dashboard."""

from dash import html

NAMES = {"^GSPC": "S&P 500", "MSFT": "Microsoft", "TSLA": "Tesla"}


def kpi_cards(table):
    """Une carte par série, à partir de summary_table."""
    cards = []
    for ticker, row in table.iterrows():
        lines = [html.H3(NAMES[ticker]), html.P(f"Performance : {row['performance_pct']:+.2f} %")]
        if ticker != "^GSPC":
            lines.append(html.P(f"Écart à l'indice : {row['ecart_indice_pp']:+.2f} pp"))
        cards.append(html.Div(lines, style={"flex": 1, "border": "1px solid", "padding": "10px"}))
    return cards
