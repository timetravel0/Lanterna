from offline_library.roads import compile_map
from offline_library.atlas import query
import pytest


def test_atlas(tmp_path):
    a, b = (1, 1, 1), (2, 1.002, 1.001)
    compile_map(
        tmp_path, [(a, b, True, True, "no")], [], "fixture", "test", [("Test 1", 1, 1)]
    )
    data = query(tmp_path, "/atlas", {})
    assert data["addresses"][0][0] == "Test 1"
    assert any(query(tmp_path, "/tile", dict(x=[x], y=[y])) for x, y in data["tiles"])
    params = dict(x=["1"], y=["1"], u=["1.002"], v=["1.001"], mode=["car"])
    assert query(tmp_path, "/path", params)["distance"] > 200
    with pytest.raises(ValueError):
        query(tmp_path, "/path", dict(params, x=["50"]))


def test_map_pairing(tmp_path):
    from offline_library.setup import install_core
    from offline_library.server import make_server
    import threading, urllib.request, urllib.error, json

    install_core(tmp_path)
    compile_map(
        tmp_path,
        [((1, 1, 1), (2, 1.002, 1.001), True, True, "no")],
        [],
        "fixture",
        "test",
    )
    srv = make_server(tmp_path, 0, True, "123456")
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:" + str(srv.server_port)
    try:
        with pytest.raises(urllib.error.HTTPError) as e:
            urllib.request.urlopen(base + "/atlas")
        assert e.value.code == 401
        assert (
            b"/routes?code=123456"
            in urllib.request.urlopen(base + "/?code=123456").read()
        )
        req = urllib.request.Request(
            base + "/atlas", headers={"X-Lanterna-Code": "123456"}
        )
        assert json.load(urllib.request.urlopen(req))["tiles"]
    finally:
        srv.shutdown()
        srv.server_close()
