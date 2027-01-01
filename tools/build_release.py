"""Build the downloadable release bundle: app + Core + map + notes.
Large ZIM packs stay on the Kiwix server and download via the catalogue,
so the release stays small and free to mirror."""
import hashlib, json, zipfile
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library import __version__
repo = Path(__file__).parents[1]; dist = repo / "dist"
out = repo / "release"; out.mkdir(exist_ok=True)
bundle = out / f"lanterna-v{__version__}-core.zip"
include = ["lanterna.py", "README.md", "LICENSE", "AGENTS.md"]
with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
    for name in include:
        z.write(repo / name, f"lanterna/{name}")
    for folder in ("src", "tools", "docs", "packaging", "mockup"):
        for f in sorted((repo / folder).rglob("*")):
            if f.is_file() and "__pycache__" not in str(f):
                z.write(f, f"lanterna/{f.relative_to(repo)}")
    for name in ("core.db", "manifest.json", "places.db", "map.svg",
                 "map-manifest.json", "registry.json"):
        if (dist / name).exists():
            z.write(dist / name, f"lanterna/dist/{name}")
sha = hashlib.sha256(bundle.read_bytes()).hexdigest()
notes = out / f"release-notes-v{__version__}.md"
notes.write_text(f"""# Lanterna v{__version__} — biblioteca di casa offline, gratis e open source

Bilingue IT/EN, nessun account, nessun paywall, GPL-3.0.
Core curato 220 documenti + mappa regionale nel bundle.
Pack grandi gratuiti dal catalogo Kiwix con un comando:
`python tools/download_packs.py` (totale verificato 1.871 MB,
1.839.802 articoli). Telefono/tablet: `python lanterna.py --lan`.
USB guidata: `python tools/export_usb.py /percorso/USB`.

Bundle: {bundle.name} · {bundle.stat().st_size} byte · SHA-256 {sha}
""")
print(json.dumps({"bundle": str(bundle), "bytes": bundle.stat().st_size,
                  "sha256": sha, "notes": str(notes)}, indent=2))
