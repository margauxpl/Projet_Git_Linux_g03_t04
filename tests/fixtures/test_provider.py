import pandas as pd

from src.data.provider import clean_prices


def test_clean_prices_garde_les_dates_communes():
    dates = pd.to_datetime(["2026-01-06", "2026-01-05"])
    prices = pd.DataFrame({"A": [11, 10], "B": [None, 20]}, index=dates)
    result = clean_prices(prices)
    assert list(result.index) == [dates[1]]
