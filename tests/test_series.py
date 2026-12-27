import pandas as pd
import pytest

from src.analytics.performance import base100, cumul, gap, retourJournaliers
from src.data.provider import TICKERS, clean_prices

SAMPLE = "tests/fixtures/sample_prices.csv"


@pytest.fixture
def prices():
    """Cours enregistrés dans le dépôt, lus sans connexion."""
    raw = pd.read_csv(SAMPLE, index_col="Date", parse_dates=True)
    return clean_prices(raw)


def test_echantillon_contient_les_trois_series(prices):
    assert set(prices.columns) == set(TICKERS)
    assert prices.index.is_unique
    assert prices.index.is_monotonic_increasing


def test_dates_non_alignees():
    """Chaque série a un jour en trop, seules les dates communes restent."""
    indice = pd.Series(
        [100, 101, 102], index=["2026-01-05", "2026-01-06", "2026-01-07"]
    )
    jpm = pd.Series([50, 51, 52], index=["2026-01-06", "2026-01-07", "2026-01-08"])
    gs = pd.Series([80, 81, 82], index=["2026-01-06", "2026-01-07", "2026-01-09"])
    raw = pd.DataFrame({"^GSPC": indice, "JPM": jpm, "GS": gs})
    result = clean_prices(raw)
    assert list(result.index) == ["2026-01-06", "2026-01-07"]


def test_base100_demarre_a_100(prices):
    assert base100(prices).iloc[0].tolist() == pytest.approx([100, 100, 100])


def test_base100_coherente_avec_cumul(prices):
    ecart = base100(prices).iloc[-1] - 100
    assert ecart.to_dict() == pytest.approx(cumul(prices).to_dict())


def test_rendements_composes_redonnent_cumul(prices):
    """Les rendements se composent, ils ne s'additionnent pas."""
    compose = ((1 + retourJournaliers(prices)).prod() - 1) * 100
    assert compose.to_dict() == pytest.approx(cumul(prices).to_dict())


def test_gap_compare_les_deux_actions_a_indice(prices):
    ecart = gap(prices)
    performance = cumul(prices)
    assert set(ecart.index) == {"JPM", "GS"}
    assert ecart["JPM"] == pytest.approx(performance["JPM"] - performance["^GSPC"])
