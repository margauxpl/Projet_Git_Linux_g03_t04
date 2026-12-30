# MarketPulse

JPMorgan et Goldman Sachs ont-ils fait mieux que le S&P 500 sur un an ?
L'application télécharge les cours, compare les trois séries et affiche le
résultat dans un dashboard Dash.

[![CI](https://github.com/margauxpl/Projet_Git_Linux_g03_t04/actions/workflows/ci.yml/badge.svg)](https://github.com/margauxpl/Projet_Git_Linux_g03_t04/actions/workflows/ci.yml)

Le cadrage du projet est dans [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## Instruments

| Rôle | Nom | Ticker | Cotation |
|---|---|---|---|
| Indice | S&P 500 | `^GSPC` | Indice américain |
| Instrument A | JPMorgan Chase | `JPM` | NYSE, membre du S&P 500 |
| Instrument B | Goldman Sachs | `GS` | NYSE, membre du S&P 500 |

## Installation

Il faut Linux (ou Codespaces), Git et Python 3.12 ou plus récent.
Aucun compte ni mot de passe n'est nécessaire.

```bash
git clone https://github.com/margauxpl/Projet_Git_Linux_g03_t04.git
cd Projet_Git_Linux_g03_t04
bash scripts/setup.sh
```

## Lancement

```bash
bash scripts/run.sh
```

Ouvrir ensuite http://127.0.0.1:8050. Une connexion internet est nécessaire
pour télécharger les cours. `Ctrl+C` arrête l'application.

## Tests

```bash
bash scripts/check.sh
```

Ce script lance les mêmes contrôles que la CI : `ruff check .`,
`ruff format --check .` et `pytest -q`. Les tests n'utilisent pas internet.

## Organisation du code

| Dossier | Rôle |
|---|---|
| `src/data` | Téléchargement et nettoyage des cours |
| `src/analytics` | Rendements, base 100, performance, écart à l'indice |
| `src/app` | Dashboard Dash |
| `tests` | Tests et données d'exemple |
| `scripts` | Installation, contrôles et lancement |
| `.github/workflows` | CI GitHub Actions |

## Données

- Source : Yahoo Finance, avec la bibliothèque `yfinance`.
- Période : un an par défaut, de 1 mois à 2 ans au choix, un cours par jour de
  bourse.
- Prix : clôture ajustée des dividendes et des divisions d'actions, en USD.
- Dates : on garde les dates communes aux trois séries. Un jour non coté ou
  manquant est supprimé, il n'est pas remplacé par une valeur estimée.
- `tests/fixtures/sample_prices.csv` contient des cours enregistrés du
  22/12/2025 au 22/12/2026. Ils servent aux tests, ce ne sont pas des données
  en direct.

## Calculs

| Indicateur | Formule |
|---|---|
| Rendement journalier | prix du jour / prix de la veille - 1 |
| Base 100 | prix du jour / premier prix x 100 |
| Performance cumulée | (dernier prix / premier prix - 1) x 100, en % |
| Écart à l'indice | performance de l'action - performance de l'indice, en points |

## Limites connues

- `^GSPC` est un indice de prix, sans les dividendes, alors que les cours de
  JPM et GS sont ajustés des dividendes. La comparaison avantage donc un peu
  les deux actions.
- Yahoo Finance peut être indisponible ou changer de format.
- Les performances passées ne prédisent pas les performances futures.
- L'application fonctionne en local, elle n'est pas mise en ligne.

## Équipe

| Membre | Contribution principale |
|---|---|
| Manon | Cadrage et données |
| Margaux | Analytics, script de lancement |
| Emilien | Dashboard |
| Henri | Tests, CI, scripts et documentation |
