import pandas as pd
import yfinance as yf

TICKERS = ["^GSPC", "JPM", "GS"]


def clean_prices(prices: pd.DataFrame) -> pd.DataFrame:
    """Trie par date et garde les dates communes aux trois séries."""
    result = prices.sort_index().dropna()
    if result.empty:
        raise ValueError("Aucune date commune exploitable")
    result.index.name = "Date"
    return result


def download_prices(period: str = "1y") -> pd.DataFrame:
    raw = yf.download(TICKERS, period=period, auto_adjust=True, progress=False)
    if raw.empty:
        raise ValueError("Yahoo Finance n'a renvoyé aucune donnée")
    return clean_prices(raw["Close"])
