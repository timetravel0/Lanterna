import json
import pytest
from offline_library import navigation as nav
from offline_library.pack_manager import sha256


def test_graph_validation(tmp_path):
    tile = tmp_path / "1.gph"
    tile.write_bytes(b"fixture")
    metadata = {"tiles": {"1.gph": sha256(tile)}}
    nav.verify(tmp_path, metadata)
    tile.write_bytes(b"broken")
    with pytest.raises(ValueError):
        nav.verify(tmp_path, metadata)
    with pytest.raises(ValueError):
        nav.verify(tmp_path, {"tiles": {"../1.gph": "bad"}})


def test_engine_reuses_graph(tmp_path, monkeypatch):
    pytest.importorskip("valhalla")
    metadata = {"routing": {"tiles": {}}, "source_sha256": "a" * 64}
    (tmp_path / "map-manifest.json").write_text(json.dumps(metadata))
    (tmp_path / ("routing-" + "a" * 64)).mkdir()
    created = []

    class Fake:
        def __init__(self, cfg):
            created.append(self)

        def route(self, req):
            assert req["costing"] in ("pedestrian", "auto", "bicycle")
            trip = {
                "summary": {"length": 0.01, "time": 4},
                "legs": [
                    {
                        "shape": "ofe|xAgvbdQC]",
                        "maneuvers": [
                            dict(instruction="Test", length=0.01, begin_shape_index=0)
                        ],
                    }
                ],
            }
            return dict(trip=trip, alternates=[dict(trip=trip)])

    monkeypatch.setattr(nav.engine(), "Actor", Fake)
    monkeypatch.setattr(nav, "_actor", None)
    monkeypatch.setattr(nav, "_active", None)
    for profile in ("foot", "car", "bike"):
        result = nav.directions(tmp_path, (9.521, 47.14), (9.521, 47.14), profile)
        assert (
            result["distance"] == 10
            and result["seconds"] == 4
            and result["alternatives"][0]["steps"][0]["text"] == "Test"
        )
    assert len(created) == 1
    with pytest.raises(ValueError):
        nav.directions(tmp_path, (0, 0), (0, 0), "car")


def test_no_bike_without_graph(tmp_path):
    with pytest.raises(ValueError):
        nav.directions(tmp_path, (0, 0), (0, 0), "bike")
