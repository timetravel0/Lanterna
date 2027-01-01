"""Granular pack choice: list, preset, explicit keys, or interactive.

  python tools/choose_packs.py --list
  python tools/choose_packs.py --preset famiglia
  python tools/choose_packs.py --packs medicine-it,cooking-se
  python tools/choose_packs.py            (interattivo: numeri separati da virgola)
Mostra dimensione stimata, licenza, area/lingua e stato installato prima
di scaricare; chiede conferma con totale GB e spazio libero.
"""
import shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.pack_catalog import CATALOG, PRESETS, catalog_status, download_pack, estimate_mb
dist = Path(__file__).parents[1] / "dist"; dist.mkdir(exist_ok=True)
rows = catalog_status(dist)
if "--list" in sys.argv:
    for i, r in enumerate(rows, 1):
        print(f"{i:2}. [{'x' if r['installed'] else ' '}] {r['key']:22} ~{r['approx_mb']:5} MB  "
              f"{r['area']}/{r['lang']}  {r['title']}  ({r['license']})")
    for name, preset in PRESETS.items():
        print(f"Preset {name}: ~{estimate_mb(preset['packs'])} MB — {preset['title']}")
    raise SystemExit
keys = []
if "--preset" in sys.argv:
    keys = PRESETS[sys.argv[sys.argv.index("--preset") + 1]]["packs"]
elif "--packs" in sys.argv:
    keys = [k.strip() for k in sys.argv[sys.argv.index("--packs") + 1].split(",") if k.strip()]
else:
    for i, r in enumerate(rows, 1):
        print(f"{i:2}. [{'x' if r['installed'] else ' '}] ~{r['approx_mb']:5} MB  {r['title']}")
    choice = input("Numeri da scaricare, separati da virgola (vuoto = annulla): ").strip()
    keys = [rows[int(n) - 1]["key"] for n in choice.split(",") if n.strip()]
unknown = [k for k in keys if k not in CATALOG]
if unknown:
    sys.exit(f"Pack sconosciuti: {unknown}. Usa --list.")
todo = [k for k in keys if not next(r for r in rows if r["key"] == k)["installed"]]
print(f"Da scaricare: {todo or 'niente, già installati'} · stima ~{estimate_mb(todo)} MB · "
      f"liberi {shutil.disk_usage(dist).free/1e9:.1f} GB")
if todo and input("Procedo? [s/N] ").strip().lower() not in ("s", "si", "sì", "y", "yes"):
    sys.exit("Annullato, niente scaricato.")
for key in todo:
    entry = download_pack(dist, key)
    print(f"OK {key}: {entry['bytes']/1e6:.0f} MB, checksum verificato")
