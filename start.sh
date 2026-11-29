#!/usr/bin/env sh

set -eu

cd "$(dirname "$0")"

PYTHON=${PYTHON:-python3}

if [ ! -x .venv/bin/python ]; then
    "$PYTHON" -m venv .venv
fi

. .venv/bin/activate
python -m pip install -r requirements.txt
exec python main.py
