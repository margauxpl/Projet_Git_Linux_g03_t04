# MarketPulse - Cadrage

## Équipe
Prénoms : Manon, Margaux, Emilien, Henri
TD : IF3
Référent : Tchemy Loko Steeve Davy Michel
Date : 31/12
Validation : en attente

## Question
JPMorgan et Goldman Sachs ont-ils fait mieux que le S&P 500 sur un an ?
Public : un étudiant ou un investisseur débutant.

## Instruments
Indice : S&P 500 (^GSPC)
Actions : JPMorgan Chase (JPM) et Goldman Sachs (GS), cotées au NYSE et membres du S&P 500
Devise : dollar américain (USD)

## Données
Yahoo Finance, 1 an, prix de clôture ajustés chaque jour.
On garde les dates communes aux trois séries.

## Indicateurs et dashboard
Rendements, performance cumulée, écart à l'indice.
Courbes en base 100, choix de la période, message d'erreur.

## Tâches
| Partie | Développement | Revue et fusion |
|---|---|---|
| Cadrage et données | Manon | Margaux |
| Analytics | Margaux | Henri (TonySsahr) |
| Tests et CI | Henri (TonySsahr) | Emilien |
| Dashboard | Emilien | Manon |

## Lancement et tests
For installation : `bash scripts/setup.sh`
For running : `bash scripts/run.sh`, puis ouvrir http://127.0.0.1:8050
For test : `python -m pytest -q`

## Risques et limites
Yahoo Finance peut être indisponible. Pas de mise en ligne de l'application.