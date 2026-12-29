import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.analytics.performance import base100, cumul, gap, retourJournaliers
from src.data.provider import download_prices

LABELS = {
    "^GSPC": "S&P 500 (^GSPC)",
    "JPM": "JPMorgan Chase (JPM)",
    "GS": "Goldman Sachs (GS)",
}

PERIOD_OPTIONS = [
    {"label": "1 mois", "value": "1mo"},
    {"label": "3 mois", "value": "3mo"},
    {"label": "6 mois", "value": "6mo"},
    {"label": "1 an (référence)", "value": "1y"},
    {"label": "2 ans", "value": "2y"},
]


def build_kpi_card(title: str, value: str, subtitle: str = "") -> html.Div:
    return html.Div(
        style={
            "border": "1px solid #d9d9d9",
            "borderRadius": "8px",
            "padding": "14px 18px",
            "backgroundColor": "#ffffff",
            "minWidth": "200px",
            "flex": "1",
        },
        children=[
            html.Div(title, style={"fontSize": "13px", "color": "#555"}),
            html.Div(
                value,
                style={"fontSize": "22px", "fontWeight": "bold", "margin": "6px 0"},
            ),
            html.Div(subtitle, style={"fontSize": "12px", "color": "#777"}),
        ],
    )


def create_app() -> Dash:
    app = Dash(__name__)
    app.title = "MarketPulse — JPM & GS vs S&P 500"

    app.layout = html.Div(
        style={
            "fontFamily": "Arial, sans-serif",
            "maxWidth": "1100px",
            "margin": "0 auto",
            "padding": "24px",
            "backgroundColor": "#f8f9fa",
        },
        children=[
            html.H1("MarketPulse — Comparatif S&P 500, JPMorgan & Goldman Sachs"),
            html.P(
                "Source : Yahoo Finance | Prix de clôture ajustés (USD) | "
                "Fréquence : journalière (dates communes uniquement)",
                style={"color": "#555", "marginTop": "-8px"},
            ),
            html.Div(
                style={"margin": "20px 0", "maxWidth": "280px"},
                children=[
                    html.Label("Période d'analyse :", style={"fontWeight": "bold"}),
                    dcc.Dropdown(
                        id="period-selector",
                        options=PERIOD_OPTIONS,
                        value="1y",
                        clearable=False,
                    ),
                ],
            ),
            html.Div(id="error-banner", style={"marginBottom": "16px"}),
            html.Div(
                id="kpi-container",
                style={"display": "flex", "gap": "14px", "flexWrap": "wrap"},
            ),
            html.Div(
                style={"marginTop": "24px"},
                children=[dcc.Graph(id="base100-chart")],
            ),
            html.Div(
                id="period-info",
                style={"marginTop": "10px", "fontSize": "13px", "color": "#666"},
            ),
        ],
    )

    @app.callback(
        Output("base100-chart", "figure"),
        Output("kpi-container", "children"),
        Output("error-banner", "children"),
        Output("period-info", "children"),
        Input("period-selector", "value"),
    )
    def update_dashboard(period: str):
        try:
            prices = download_prices(period=period)
            b100 = base100(prices)
            perf = cumul(prices)
            gaps = gap(prices, benchmark="^GSPC")
            daily_mean = retourJournaliers(prices).mean() * 100
        except (ValueError, KeyError, RuntimeError, OSError) as exc:
            empty_fig = go.Figure()
            empty_fig.update_layout(
                title="Données indisponibles",
                template="plotly_white",
            )
            error_msg = html.Div(
                f"Impossible de charger les données Yahoo Finance : {exc}",
                style={
                    "padding": "12px 16px",
                    "backgroundColor": "#fdecea",
                    "color": "#a94442",
                    "border": "1px solid #f5c6cb",
                    "borderRadius": "6px",
                },
            )
            return empty_fig, [], error_msg, ""

        fig = go.Figure()
        for ticker, label in LABELS.items():
            if ticker in b100.columns:
                fig.add_trace(
                    go.Scatter(
                        x=b100.index,
                        y=b100[ticker],
                        mode="lines",
                        name=label,
                    )
                )

        fig.update_layout(
            title="Évolution comparée en base 100",
            xaxis_title="Date",
            yaxis_title="Indice (Base 100)",
            hovermode="x unified",
            template="plotly_white",
            legend={"orientation": "h", "y": -0.2},
        )

        kpis = [
            build_kpi_card(
                LABELS["^GSPC"],
                f"{perf['^GSPC']:+.2f} %",
                f"Rendement journalier moyen : {daily_mean['^GSPC']:+.3f} %",
            ),
            build_kpi_card(
                LABELS["JPM"],
                f"{perf['JPM']:+.2f} %",
                f"Écart vs S&P 500 : {gaps['JPM']:+.2f} pts | "
                f"Moy/j : {daily_mean['JPM']:+.3f} %",
            ),
            build_kpi_card(
                LABELS["GS"],
                f"{perf['GS']:+.2f} %",
                f"Écart vs S&P 500 : {gaps['GS']:+.2f} pts | "
                f"Moy/j : {daily_mean['GS']:+.3f} %",
            ),
        ]

        start_date = prices.index.min().strftime("%Y-%m-%d")
        end_date = prices.index.max().strftime("%Y-%m-%d")
        info = (
            f"Période effective : du {start_date} au {end_date} "
            f"({len(prices)} séances communes)."
        )

        return fig, kpis, "", info

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=False, host="127.0.0.1", port=8050)
