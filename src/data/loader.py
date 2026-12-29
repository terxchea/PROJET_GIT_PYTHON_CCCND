"""Récupère les prix sur Yahoo Finance et les range dans un tableau propre."""

import pandas as pd
import yfinance as yf

TICKERS = ["^GSPC", "MSFT", "TSLA"]
START = "2025-12-24"
END = "2026-12-25"  # Yahoo n'inclut pas le dernier jour demandé


def download_prices() -> pd.DataFrame:
    """Télécharge les données brutes (il faut internet)."""
    return yf.download(
        TICKERS, start=START, end=END, auto_adjust=True, progress=False, threads=False
    )


def normalize(raw: pd.DataFrame) -> pd.DataFrame:
    """Garde les prix de clôture : une date par ligne, une colonne par ticker."""
    if raw.empty:
        raise ValueError("Aucune donnée reçue de Yahoo Finance.")

    prices = raw["Close"]
    missing = [t for t in TICKERS if t not in prices.columns or prices[t].isna().all()]
    if missing:
        raise ValueError(f"Données absentes pour : {', '.join(missing)}")

    prices = prices[TICKERS].astype("float64")
    prices.index = pd.to_datetime(prices.index).tz_localize(None).normalize()
    prices.index.name = "date"
    prices.columns.name = None
    return prices.sort_index()


def load_prices() -> pd.DataFrame:
    """Télécharge puis range les prix."""
    return normalize(download_prices())
