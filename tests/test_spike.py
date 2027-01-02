import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.pack_builder import build_all
from offline_library.search import search_all, search_zim
from offline_library.server import render

import tempfile
_TMP = tempfile.TemporaryDirectory()
DIST = Path(_TMP.name)

def test_build_manifest_no_nc():
    m = build_all(DIST)
    assert m["documents"] >= 10 and m["nc_content"] is False
    assert all(p["bytes"] > 0 and len(p["sha256"]) == 64 for p in m["packs"])

def test_unified_search_and_zim():
    assert search_all(DIST, "tubo che perde", 3)[0]["id"] == "guida-tubo"
    assert any(r["id"] == "guida-ustione" for r in search_zim(DIST / "sample.zim", "scottatura acqua", 5))

def test_render_badge_splash_no_external_assets():
    page = render(DIST, "pane senza forno")
    assert "v1.0.0-rc4" in page and "worlds.hiddenbytes.dev" in page
    assert "http://" not in page.replace("https://worlds.hiddenbytes.dev", "")
