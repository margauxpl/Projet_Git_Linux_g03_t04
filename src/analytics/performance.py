import pandas as pd


def retourJournaliers(prices: pd.DataFrame) -> pd.DataFrame:
    """rendement enttre deux dates à la suite."""
    return prices.pct_change().dropna()


def base100(prices: pd.DataFrame) -> pd.DataFrame:
    """Remet la serie a 100 a la premiere date."""
    return prices / prices.iloc[0] * 100


def cumul(prices: pd.DataFrame) -> pd.Series:
    """Performance totale en % sur la période"""
    return (prices.iloc[-1] / prices.iloc[0] - 1) * 100


def gap(prices: pd.DataFrame, benchmark: str = "^GSPC") -> pd.Series:
    """Écart de performance de chaque action face à l'indice en %."""
    performance = cumul(prices)
    return performance.drop(benchmark) - performance[benchmark]
