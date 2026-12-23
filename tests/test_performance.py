import pandas as pd
import pytest

from src.analytics.performance import base100, cumul, gap, retourJournaliers


@pytest.fixture
def prices():
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"])
    return pd.DataFrame(
        {
            "^GSPC": [1000.0, 1050.0, 1100.0],
            "JPM": [50.0, 55.0, 60.0],
            "GS": [200.0, 210.0, 190.0],
        },
        index=dates,
    )


def test_retourJournaliers(prices):
    assert retourJournaliers(prices)["JPM"].iloc[0] == pytest.approx(0.10)


def test_base100(prices):
    result = base100(prices)
    assert result.iloc[0].tolist() == [100, 100, 100]
    assert result["JPM"].iloc[-1] == pytest.approx(120)


def test_cumul(prices):
    assert cumul(prices)["GS"] == pytest.approx(-5)


def test_gap(prices):
    ecart = gap(prices)
    assert ecart["JPM"] == pytest.approx(10)
    assert ecart["GS"] == pytest.approx(-15)
