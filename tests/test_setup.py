from offline_library.setup import ready, install_core
from offline_library.server import render


def test_resume(tmp_path):
    (tmp_path / "core.db").write_bytes(b"partial")
    assert not ready(tmp_path)
    install_core(tmp_path)
    assert ready(tmp_path)
    assert (
        "guida" in render(tmp_path, "pane senza forno").lower()
        or "pane" in render(tmp_path, "pane senza forno").lower()
    )
    (tmp_path / "core.db").write_bytes(b"broken")
    assert not ready(tmp_path)
