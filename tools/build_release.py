"""Build the downloadable release bundle: tools only, no downloaded data.
Core, map and packs are fetched by tools/setup_all.py from official
sources, so repo and release stay light and free to mirror."""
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
sha = hashlib.sha256(bundle.read_bytes()).hexdigest()
notes = out / f"release-notes-v{__version__}.md"
notes.write_text(f"""# Lanterna v{__version__} — biblioteca di casa offline, gratis e open source

Bilingue IT/EN, nessun account, nessun paywall, GPL-3.0.
Solo strumenti, nessun dato scaricato nel bundle.
Un comando scarica e costruisce tutto dalle fonti ufficiali:
`python tools/setup_all.py` (totale verificato 1.871 MB,
1.839.802 articoli). Telefono/tablet: `python lanterna.py --lan`.
USB guidata: `python tools/export_usb.py /percorso/USB`.

Bundle: {bundle.name} · {bundle.stat().st_size} byte · SHA-256 {sha}
""")
print(json.dumps({"bundle": str(bundle), "bytes": bundle.stat().st_size,
                  "sha256": sha, "notes": str(notes)}, indent=2))
