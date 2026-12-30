"""Lance le dashboard sur http://127.0.0.1:8050"""

from dash import Dash

from src.analytics.align import align_series
from src.app.callbacks import add_callbacks
from src.app.layout import error_layout, main_layout
from src.data.source import get_data


def create_app() -> Dash:
    """Charge les données et construit la page."""
    app = Dash(__name__)
    prices, source, message = get_data()
    if prices is None:
        app.layout = error_layout(message)
        return app

    prices, report = align_series(prices)
    app.layout = main_layout(prices, source, message, report["dropped_dates"])
    add_callbacks(app, prices)
    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8050)
