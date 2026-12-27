import pandas as pd
import pytest

from src.data.provider import clean_prices


def test_clean_prices_garde_les_dates_communes():
    """Une date avec un prix manquant est supprimée."""
    dates = pd.to_datetime(["2026-01-06", "2026-01-05"])
    prices = pd.DataFrame({"A": [11, 10], "B": [None, 20]}, index=dates)
    result = clean_prices(prices)
    assert list(result.index) == [dates[1]]


def test_clean_prices_refuse_des_donnees_vides():
    """Sans date commune, on veut une erreur claire."""
    prices = pd.DataFrame({"A": [None], "B": [20]})
    with pytest.raises(ValueError):
        clean_prices(prices)


def test_clean_prices_trie_les_dates():
    """La performance dépend de la première et de la dernière date."""
    dates = pd.to_datetime(["2026-01-06", "2026-01-05"])
    prices = pd.DataFrame({"A": [11, 10], "B": [21, 20]}, index=dates)
    result = clean_prices(prices)
    assert result["A"].tolist() == [10, 11]
