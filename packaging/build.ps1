$ErrorActionPreference = "Stop"
Set-Location "$PSScriptRoot/.."
py -3.12 -m venv .venv-build
.venv-build/Scripts/python.exe -m pip install pyinstaller -r requirements.txt
if ($LASTEXITCODE) { exit $LASTEXITCODE }
.venv-build/Scripts/python.exe tools/bundle.py
exit $LASTEXITCODE
