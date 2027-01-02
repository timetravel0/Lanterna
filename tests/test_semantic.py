from offline_library import semantic as sem
from offline_library.maintenance import execute, page


def test_no_model_no_inference(tmp_path, monkeypatch):
    def fail(*args):
        raise AssertionError()

    monkeypatch.setattr(sem, "nearest", fail)
    assert sem.hybrid(tmp_path, "simple test", [1, 2], 1) == [1]
    assert sem.status(tmp_path) == "lexical"
    assert "semantic-install" in page(tmp_path)


def test_broken_index_fallback(tmp_path):
    (tmp_path / "semantic").mkdir()
    (tmp_path / "semantic/enabled").touch()
    assert sem.hybrid(tmp_path, "missing data", [1], 3) == [1]
    assert sem.status(tmp_path) == "fallback"
    execute(tmp_path, "semantic-disable", None, print)
    assert sem.status(tmp_path) == "lexical"


def test_preserve_places(tmp_path, monkeypatch):
    (tmp_path / "semantic").mkdir()
    (tmp_path / "semantic/enabled").touch()
    poi = dict(origin="mappa", id="near")
    doc = dict(origin="core", id="article")
    monkeypatch.setattr(sem, "nearest", lambda *args: [(doc, 0.9)])
    assert sem.hybrid(tmp_path, "nearby pharmacy", [poi], 3) == [poi, doc]
    assert sem.hybrid(tmp_path, "nearby pharmacy", [doc], 3) == [doc]
