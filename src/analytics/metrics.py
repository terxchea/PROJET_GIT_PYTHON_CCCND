import pandas as pd


def daily_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Rendement de chaque jour par rapport à la veille."""
    return df.pct_change()


def rebase_100(df: pd.DataFrame) -> pd.DataFrame:
    """Ramène chaque série à 100 au premier jour."""
    return 100 * df / df.iloc[0]


def cumulative_performance(df: pd.DataFrame) -> pd.DataFrame:
    """Variation de chaque série depuis le premier jour."""
    return df / df.iloc[0] - 1
