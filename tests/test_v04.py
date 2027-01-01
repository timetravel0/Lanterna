import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.map_pack import build_map_pack, search_places
from offline_library.vault import index_vault, search_vault
from offline_library import pack_manager as pm

def test_map_pack_attribution_and_search(tmp_path):
    places = [{"name": "Farmacia Test", "kind": "pharmacy", "lat": 44.49, "lon": 11.34, "osm_id": 1}]
    m = build_map_pack(tmp_path, "Zona test", (44.48, 11.32, 44.52, 11.38), places)
    assert m["places"] == 1 and m["attribution"].startswith("© OpenStreetMap")
    assert "OpenStreetMap contributors" in (tmp_path / "map.svg").read_text()
    assert search_places(tmp_path, "pharmacy")[0]["name"] == "Farmacia Test"

def test_vault_local_search(tmp_path):
    vault = tmp_path / "vault"; vault.mkdir()
    (vault / "garanzia-forno.md").write_text("Garanzia forno: assistenza e data acquisto.")
    out = index_vault(vault, tmp_path / "dist")
    assert out["documents"] == 1 and out["local_only"] is True
    hits = search_vault(tmp_path / "dist", "garanzia forno")
    assert hits and hits[0]["license"] == "privato"

def test_pack_manager_checksum_and_remove(tmp_path):
    pack = tmp_path / "core.db"; pack.write_bytes(b"lanterna")
    manifest = {"license_code": "GPL-3.0-or-later",
                "packs": [{"file": "core.db", "sha256": pm.sha256(pack)}]}
    entry = pm.install_pack(tmp_path / "dist", pack, manifest, "core")
    assert entry["enabled"] and entry["free"]
    bad = {"packs": [{"file": "core.db", "sha256": "0" * 64}]}
    try:
        pm.install_pack(tmp_path / "dist", pack, bad, "bad"); assert False
    except ValueError:
        pass
    pm.set_enabled(tmp_path / "dist", "core", False)
    assert pm.list_packs(tmp_path / "dist")["core"]["enabled"] is False
    pm.remove_pack(tmp_path / "dist", "core")
    assert pm.list_packs(tmp_path / "dist") == {}
