#!/usr/bin/env sh

set -eu

cd "$(dirname "$0")"

PYTHON=${PYTHON:-python3}

"$PYTHON" -m pip install -r requirements.txt
exec "$PYTHON" main.py
