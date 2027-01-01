#!/bin/sh
# Build Lanterna single-file executable (Linux/macOS). GPL-3.0-or-later.
set -e
cd "$(dirname "$0")/.."
python3 -m venv .venv-build
.venv-build/bin/pip install --upgrade pip pyinstaller libzim
.venv-build/bin/pyinstaller --onefile --name lanterna \
  --paths src --hidden-import libzim --hidden-import uuid lanterna.py
echo "Fatto: dist/lanterna  (prova: ./dist/lanterna --lan)"
