#!/usr/bin/env bash
set -euo pipefail
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
mkdir -p data logs
python -c "from cryptopilot.database import initialize_database; initialize_database(); print('CryptoPilot database initialized.')"
