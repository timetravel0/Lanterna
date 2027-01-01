from offline_library.ranking import rank
from offline_library.server import render
from offline_library.setup import install_core
from offline_library.search import search_all
from offline_library.map_pack import build_map_pack


def test_place_beats_dictionary():
    rows = [
        dict(id=str(i), title="pharmacy", body="dictionary", origin="zim")
        for i in range(20)
    ]
    rows.append(dict(id="poi", title="Test", body="pharmacy", origin="mappa"))
    for word in ["farmacia", "pharmacy"]:
        assert rank(rows, word, 1)[0]["id"] == "poi"


def test_school_and_map(tmp_path):
    install_core(tmp_path)
    assert render(tmp_path, kids=True).count("<article>") >= 3
    build_map_pack(
        tmp_path,
        "Test",
        (1, 1, 2, 2),
        [dict(name="Test", lat=1.2, lon=1.3, kind="pharmacy", osm_id=1)],
    )
    assert search_all(tmp_path, "farmacia", 1)[0]["origin"] == "mappa"
