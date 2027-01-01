import pytest
from offline_library.updates import activate, rollback
from offline_library.pack_manager import sha256, list_packs


def test_atomic_rollback(tmp_path):
    def add(name, bad=False):
        f = tmp_path / name
        f.write_text(name)
        activate(
            tmp_path,
            "demo",
            f,
            "bad" if bad else sha256(f),
            "fixture",
            dict(title="Demo", license="CC0"),
        )

    add("one.zim")
    with pytest.raises(ValueError):
        add("two.zim", True)
    assert list_packs(tmp_path)["demo"]["file"] == "one.zim"
    add("two.zim")
    assert rollback(tmp_path, "demo")["file"] == "one.zim"
    assert rollback(tmp_path, "demo")["file"] == "two.zim"
