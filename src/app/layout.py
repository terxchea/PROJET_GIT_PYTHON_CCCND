"""Mise en page du dashboard."""

import plotly.express as px
from dash import dcc, html

from src.analytics.compare import summary_table
from src.analytics.metrics import rebase_100
from src.analytics.periods import PERIODS
from src.app.components import kpi_cards

METRICS = ["Base 100", "Rendement cumulé (%)"]


def make_figure(df, title):
    """Une courbe par série."""
    return px.line(df, labels={"date": "Date", "value": title, "variable": "Série"})


def error_layout(message):
    """Page affichée quand il n'y a aucune donnée."""
    return html.Div([html.H1("MarketPulse"), html.P(message)])


def main_layout(prices, source, message, dropped_dates):
    """Page avec l'en-tête, les choix, le graphique et les cartes."""
    start, end = prices.index.min(), prices.index.max()
    return html.Div(
        [
            html.H1("MarketPulse"),
            html.P("S&P 500 (^GSPC), Microsoft (MSFT) et Tesla (TSLA)"),
            html.P(f"Source : Yahoo Finance ({source})"),
            html.P(f"Données quotidiennes du {start:%d/%m/%Y} au {end:%d/%m/%Y}, base 100 et %"),
            html.P(message),
            dcc.RadioItems(list(PERIODS), "1A", id="period", inline=True),
            dcc.RadioItems(METRICS, "Base 100", id="metric", inline=True),
            dcc.Graph(id="chart", figure=make_figure(rebase_100(prices), "Base 100")),
            html.Div(
                kpi_cards(summary_table(prices)),
                id="cards",
                style={"display": "flex", "gap": "10px"},
            ),
            html.P(f"Dates écartées : {dropped_dates}"),
            html.P("Le S&P 500 est sans dividendes. Ce n'est pas un conseil en investissement."),
        ],
        style={"fontFamily": "Arial", "margin": "20px"},
    )
