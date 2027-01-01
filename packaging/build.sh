#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -m venv .venv-build
.venv-build/bin/python -m pip install pyinstaller -r requirements.txt
.venv-build/bin/python tools/bundle.py
