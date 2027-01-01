import pytest
from cryptography.exceptions import InvalidTag
from offline_library.private_files import backup, restore
from offline_library.vault import index_vault
from offline_library.search import search_all
from offline_library.setup import install_core


def test_backup(tmp_path):
    src = tmp_path / "src"
    src.mkdir()
    (src / "memo.txt").write_text("privatissimo")
    d = tmp_path / "dist"
    install_core(d)
    index_vault(src, d)
    assert search_all(d, "privatissimo")
    assert not search_all(d, "privatissimo", private=False)
    archive = tmp_path / "backup"
    backup(src, archive, "fixture strong pass")
    with pytest.raises(InvalidTag):
        restore(archive, tmp_path / "bad", "wrong password")
    restore(archive, tmp_path / "ok", "fixture strong pass")
    assert (tmp_path / "ok/memo.txt").read_text() == "privatissimo"
