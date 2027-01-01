import pytest
from offline_library.catalog import BUNDLED, load, validate, choose
from offline_library.maintenance import execute
from offline_library.pack_manager import install_pack, sha256, list_packs


def test_catalog_validation(tmp_path):
    d = load(BUNDLED)
    d["presets"]["casa"]["packs"].append("unknown")
    with pytest.raises(ValueError):
        validate(d)
    d = load(BUNDLED)
    d["regions"]["alpine"]["url"] = "https://example.org/t.osm.pbf"
    with pytest.raises(ValueError):
        validate(d)
    d = load(BUNDLED)
    d["packs"]["medicine-it"]["license"] = "CC BY-NC"
    with pytest.raises(ValueError):
        validate(d)
    bad = tmp_path / "bad.json"
    bad.write_text("{}")
    with pytest.warns(UserWarning):
        assert choose(bad) == load(BUNDLED)


def test_pack_lifecycle(tmp_path):
    f = tmp_path / "demo.zim"
    f.write_bytes(b"test")
    k = "medicine-it"
    install_pack(tmp_path, f, dict(packs=[dict(file=f.name, sha256=sha256(f))]), k)
    assert execute(tmp_path, "disable", k, print) == False
    assert execute(tmp_path, "enable", k, print) == True
    execute(tmp_path, "remove", k, print)
    assert not list_packs(tmp_path) and not (tmp_path / "packs" / f.name).exists()
