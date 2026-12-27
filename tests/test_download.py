import pandas as pd
import pytest

from src.data import provider


@pytest.fixture
def raw():
    """Imite le format de yfinance : (champ, ticker) en colonnes."""
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    colonnes = pd.MultiIndex.from_product([["Close", "Volume"], provider.TICKERS])
    valeurs = [[1000.0, 50.0, 200.0, 1, 1, 1], [1010.0, 51.0, 202.0, 1, 1, 1]]
    return pd.DataFrame(valeurs, index=dates, columns=colonnes)


def test_download_prices_garde_la_cloture_ajustee(monkeypatch, raw):
    appel = {}

    def faux_download(tickers, **options):
        appel.update(options, tickers=tickers)
        return raw

    monkeypatch.setattr(provider.yf, "download", faux_download)
    result = provider.download_prices("6mo")
    assert list(result.columns) == provider.TICKERS
    assert result["JPM"].tolist() == [50.0, 51.0]
    assert appel["tickers"] == provider.TICKERS
    assert appel["period"] == "6mo"
    assert appel["auto_adjust"] is True


def test_download_prices_refuse_une_reponse_vide(monkeypatch):
    monkeypatch.setattr(provider.yf, "download", lambda *a, **k: pd.DataFrame())
    with pytest.raises(ValueError, match="Yahoo Finance"):
        provider.download_prices()


def test_download_prices_refuse_une_serie_absente(monkeypatch, raw):
    raw[("Close", "GS")] = None
    monkeypatch.setattr(provider.yf, "download", lambda *a, **k: raw)
    with pytest.raises(ValueError, match="Aucune date commune"):
        provider.download_prices()
