"""Build the MVP Core pack: original guides + real curated selection.

Fetches Wikipedia IT/Simple EN extracts and Cooking Stack Exchange Q&A
from official APIs with attribution, then builds dist/core.db (SQLite
FTS5), dist/sample.zim and dist/manifest.json. Anyone can rebuild it.
"""

import json, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.setup import install_core

dist = Path(__file__).parents[1] / "dist"
install_core(dist, online=True)
manifest = json.loads((dist / "manifest.json").read_text(encoding="utf8"))
print(
    json.dumps(
        {k: manifest[k] for k in ("version", "documents", "packs", "nc_content")},
        indent=2,
    )
)
