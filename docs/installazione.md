# Installare Lanterna (gratis, senza account)

## Modo più semplice: eseguibile singolo

Scarica `lanterna` (Linux/macOS) o `lanterna.exe` (Windows) dalla pagina
Releases, mettilo in una cartella e avvialo con doppio clic. Si apre il
browser su Lanterna. Nessuna installazione, nessun account.

Primo avvio: costruisci il pack Core una volta sola (serve internet):
`python tools/build_core.py` dal repo, oppure scarica il pack Core dalla
release e mettilo nella cartella `dist/` accanto all'eseguibile.

## Telefono e tablet sul Wi-Fi di casa

Avvia con `lanterna --lan`: il computer mostra un indirizzo e un codice
di abbinamento a 6 cifre. Sul telefono, stesso Wi-Fi di casa, apri
quell'indirizzo. Il codice cambia a ogni avvio e va dato solo in famiglia.
Senza `--lan`, Lanterna è raggiungibile solo da questo computer.

## Da sorgente (sviluppatori)

```sh
python3 -m venv .venv && .venv/bin/pip install libzim
.venv/bin/python tools/build_core.py
.venv/bin/python lanterna.py --lan
```

## Build eseguibili

Linux/macOS: `packaging/build.sh` · Windows: `packaging/build.ps1`.
Build automatiche per i tre sistemi: copia `docs/ci/build-release.yml`
in `.github/workflows/` (passo di Daniele/Codex, permesso workflows).

## Avvisi onesti

Eseguibili non firmati: Windows SmartScreen e macOS Gatekeeper possono
chiedere conferma al primo avvio. La firma digitale è un residuale
dichiarato, non un paywall: Lanterna resta gratis e open source.
