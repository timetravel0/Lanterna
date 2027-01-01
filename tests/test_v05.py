import json, sys, threading, urllib.request, urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.server import make_server


def _serve(tmp_path, lan=False, code=None):
    srv = make_server(tmp_path, port=0, lan=lan, pairing_code=code)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def test_health_and_local_ui(tmp_path):
    srv, port = _serve(tmp_path)
    health = json.loads(
        urllib.request.urlopen(f"http://127.0.0.1:{port}/health.json").read()
    )
    assert health["name"] == "lanterna" and health["status"] == "ok"
    page = urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
    assert "LANTERNA v1.0.0-rc2" in page and "worlds.hiddenbytes.dev" in page
    srv.shutdown()


def test_lan_requires_pairing_code(tmp_path):
    srv, port = _serve(tmp_path, lan=True, code="123456")
    try:
        urllib.request.urlopen(f"http://127.0.0.1:{port}/")
        assert False, "senza codice deve rifiutare"
    except urllib.error.HTTPError as e:
        assert e.code == 401
    page = (
        urllib.request.urlopen(f"http://127.0.0.1:{port}/?code=123456").read().decode()
    )
    assert "Lanterna" in page
    srv.shutdown()


def test_lan_search_without_private_data(tmp_path):
    from offline_library.setup import install_core
    from offline_library.vault import index_vault

    install_core(tmp_path)
    files = tmp_path / "vault"
    files.mkdir()
    (files / "hidden.txt").write_text("superprivato")
    index_vault(files, tmp_path)
    srv, port = _serve(tmp_path, True, "123456")
    try:
        base = f"http://127.0.0.1:{port}/?code=123456&q="
        assert (
            "Pane senza forno" in urllib.request.urlopen(base + "pane").read().decode()
        )
        assert (
            "hidden.txt"
            not in urllib.request.urlopen(base + "superprivato").read().decode()
        )
    finally:
        srv.shutdown()
        srv.server_close()
