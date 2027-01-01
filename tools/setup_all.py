"""One command from empty repo to full Lanterna: build Core, map, packs.

The repo ships tools only, never downloaded data. This script fetches
everything from official sources and verifies checksums:
  python tools/setup_all.py              Core + mappa campione + 7 pack (~1,87 GB)
  python tools/setup_all.py --light      solo Core curato + mappa
  python tools/setup_all.py --map "Nome" sud ovest nord est
  python tools/setup_all.py --preset casa|famiglia|completa|leggera
  python tools/setup_all.py --packs medicine-it,cooking-se
  python tools/setup_all.py --choose     scelta granulare interattiva
"""
import subprocess, sys
from pathlib import Path
repo = Path(__file__).parents[1]
py = sys.executable
CORE_PACKS = ["wikipedia-it-top", "simple-english-mini", "cooking-se",
              "wiktionary-it", "medicine-it", "medicine-en-mini", "wiktionary-simple"]
def run(*args):
    print("+", " ".join(args), flush=True)
    subprocess.run([py, *args], cwd=repo, check=True)
run("tools/build_core.py")
if "--map" in sys.argv:
    i = sys.argv.index("--map")
    run("tools/build_map.py", *sys.argv[i + 1:i + 6])
else:
    try:
        run("tools/build_map.py", "Bologna centro", "44.48", "11.32", "44.52", "11.38")
    except subprocess.CalledProcessError:
        print("Overpass non disponibile. Provo la regione alpina di esempio.",flush=True)
        run("tools/region.py")
if "--choose" in sys.argv:
    run("tools/choose_packs.py")
elif "--preset" in sys.argv:
    run("tools/choose_packs.py", "--preset", sys.argv[sys.argv.index("--preset") + 1])
elif "--packs" in sys.argv:
    run("tools/choose_packs.py", "--packs", sys.argv[sys.argv.index("--packs") + 1])
elif "--light" not in sys.argv:
    run("tools/download_packs.py", *CORE_PACKS)
print("Lanterna pronta: python lanterna.py --lan")
