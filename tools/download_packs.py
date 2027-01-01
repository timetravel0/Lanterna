"""Download free Core packs from the official Kiwix server and verify.
Usage: download_packs.py [pack-key ...]  (default: the full ~1,87 GB Core set)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.pack_catalog import CATALOG, core_total_bytes, download_pack
dist = Path(__file__).parents[1] / "dist"
keys = sys.argv[1:] or ["wikipedia-it-top", "simple-english-mini", "cooking-se",
                        "wiktionary-it", "medicine-it", "medicine-en-mini", "wiktionary-simple"]
for key in keys:
    print(f"Scarico {key}: {CATALOG[key]['title']} (~{CATALOG[key]['approx_mb']} MB)…", flush=True)
    entry = download_pack(dist, key)
    print(json.dumps(entry, indent=2, ensure_ascii=False))
print(f"Totale Core+pack abilitati: {core_total_bytes(dist)/1e6:.0f} MB")
