# MarketPulse - Cadrage

## Équipe
Prénoms : Manon, Margaux, Emilien, Henri
TD : IF3
Référent : Tchemy Loko Steeve Davy Michel
Dépôt : https://github.com/margauxpl/Projet_Git_Linux_g03_t04
Date : 31/12
Validation : en attente

## Question
JPMorgan et Goldman Sachs ont-ils fait mieux que le S&P 500 sur un an ?
Public : un étudiant ou un investisseur débutant.

## Instruments
Indice : S&P 500 (^GSPC)
Actions : JPMorgan Chase (JPM) et Goldman Sachs (GS), cotées au NYSE et membres du S&P 500
Devise : dollar américain (USD)
Justification : deux grandes banques du même secteur et du même indice, donc
comparables entre elles et avec le S&P 500.

## Données
Yahoo Finance, 1 an, prix de clôture ajustés chaque jour.
L'ajustement tient compte des dividendes et des divisions d'actions.
On garde les dates communes aux trois séries.
Une valeur manquante supprime la date, elle n'est pas estimée.

## Indicateurs et dashboard
Rendements, performance cumulée, écart à l'indice.
Courbes en base 100, choix de la période, message d'erreur.
Page : titre, choix de la période, indicateurs, puis graphique des trois courbes.

## Tâches
| Issue | Partie | Développement | Revue et fusion |
|---|---|---|---|
| #1, #2 | Cadrage et données | Manon | Margaux |
| #3 | Analytics | Margaux | Henri |
| #4 | Dashboard | Emilien | Manon |
| #5 | Tests et CI | Henri | Emilien |
| #5 | README | Henri | Margaux |
| #11 | Script de lancement et cadrage | Margaux | Manon |

Les critères d'acceptation sont dans chaque Issue.

## Lancement et tests
Installation : `bash scripts/setup.sh`
Lancement : `bash scripts/run.sh`, puis ouvrir http://127.0.0.1:8050
Tests : `bash scripts/check.sh`

## Risques et limites
Yahoo Finance peut être indisponible.
L'indice est sans dividendes alors que les actions sont ajustées des dividendes.
Exclusions : pas de mise en ligne, pas de Bloomberg, pas de conseil financier.
