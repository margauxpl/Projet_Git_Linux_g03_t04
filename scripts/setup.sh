#!/usr/bin/env bash
# Crée l'environnement Python et installe les dépendances.
set -e
cd "$(dirname "$0")/.."

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
