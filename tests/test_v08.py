import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.usb_export import export_usb, verify_usb

def test_usb_export_excludes_vault_and_verifies(tmp_path):
    repo = tmp_path / "repo"; dist = repo / "dist"
    (repo / "src").mkdir(parents=True); (repo / "tools").mkdir(); (repo / "docs").mkdir()
    dist.mkdir(); (dist / "packs").mkdir()
    for name in ("lanterna.py", "README.md", "LICENSE"):
        (repo / name).write_text(name)
    (dist / "core.db").write_bytes(b"core"); (dist / "vault.db").write_bytes(b"private")
    (dist / "registry.json").write_text('{"packs": {}}')
    manifest = export_usb(repo, dist, tmp_path / "usb")
    target = tmp_path / "usb" / "Lanterna"
    assert not (target / "dist" / "vault.db").exists()
    assert (target / "AVVIA-Lanterna.bat").exists()
    assert verify_usb(target)["ok"]
    (target / "dist" / "core.db").write_bytes(b"corrupt!")
    assert not verify_usb(target)["ok"]
