"""Build the MVP Core pack: original guides + real curated selection.

Fetches Wikipedia IT/Simple EN extracts and Cooking Stack Exchange Q&A
from official APIs with attribution, then builds dist/core.db (SQLite
FTS5), dist/sample.zim and dist/manifest.json. Anyone can rebuild it.
"""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.content import DOCUMENTS
from offline_library.guides import GUIDES
from offline_library.pack_builder import build_all
from offline_library.pipeline import fetch_real_selection

real = fetch_real_selection(Path(__file__).parents[1] / 'dist' / 'selection-cache.json')
documents = DOCUMENTS + GUIDES + real
manifest = build_all(Path(__file__).parents[1] / "dist", documents, core_name="core.db")
print(json.dumps({k: manifest[k] for k in ("version", "documents", "packs", "nc_content")},
                 indent=2, ensure_ascii=False))
print("Per lingua/area:", dict(Counter((d.lang, d.area) for d in documents)))
print("Guide originali:", len(DOCUMENTS) + len(GUIDES), "· selezione reale:", len(real))
