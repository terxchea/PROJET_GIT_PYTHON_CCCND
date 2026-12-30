"""Met à jour la page quand on change la période ou la métrique."""

from dash import Input, Output

from src.analytics.compare import summary_table
from src.analytics.metrics import cumulative_performance, rebase_100
from src.analytics.periods import select_period
from src.app.components import kpi_cards
from src.app.layout import make_figure


def update_page(prices, period, metric):
    """Recalcule le graphique et les cartes sur la période choisie."""
    df = select_period(prices, period)
    if metric == "Base 100":
        figure = make_figure(rebase_100(df), metric)
    else:
        figure = make_figure(cumulative_performance(df) * 100, metric)
    return figure, kpi_cards(summary_table(df))


def add_callbacks(app, prices):
    @app.callback(
        Output("chart", "figure"),
        Output("cards", "children"),
        Input("period", "value"),
        Input("metric", "value"),
    )
    def update(period, metric):
        return update_page(prices, period, metric)
