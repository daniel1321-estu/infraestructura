#!/usr/bin/env bash
# Prepara el entorno local: venv + dependencias + .env
set -euo pipefail
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
[ -f .env ] || cp .env.example .env
echo "Listo. Edita .env y ejecuta: source .venv/bin/activate && pytest"
