# Build Lanterna single-file executable (Windows). GPL-3.0-or-later.
Set-Location (Join-Path $PSScriptRoot "..")
py -m venv .venv-build
.venv-build\Scripts\pip install --upgrade pip pyinstaller libzim
.venv-build\Scripts\pyinstaller --onefile --name lanterna --paths src --hidden-import libzim --hidden-import uuid lanterna.py
Write-Host "Fatto: dist\lanterna.exe  (prova: .\dist\lanterna.exe --lan)"
