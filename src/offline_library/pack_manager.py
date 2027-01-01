"""Pack manager module — free packs, verified, reversible.

Purpose: list/install/remove optional packs (SQLite/ZIM/map) with
checksum verification against their manifest; never paywalled.
Inputs: pack file + manifest JSON. Outputs: registry.json in dist.
Residual: download from releases/mirrors/torrent plugs in here later;
local install proves verification, enable/disable and removal.
"""

import hashlib, json, shutil
from pathlib import Path


def _registry(dist: Path) -> dict:
    f = dist / "registry.json"
    return json.loads(f.read_text()) if f.exists() else {"packs": {}}


def _save(dist: Path, reg: dict) -> None:
    dist.mkdir(parents=True, exist_ok=True)
    import tempfile

    with tempfile.NamedTemporaryFile(
        dir=dist, mode="w", encoding="utf8", delete=False
    ) as f:
        json.dump(reg, f, indent=2)
    Path(f.name).replace(dist / "registry.json")


def sha256(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def install_pack(dist: Path, pack_file: Path, manifest: dict, name: str) -> dict:
    expected = None
    for entry in manifest.get("packs", []):
        if entry.get("file") == pack_file.name:
            expected = entry.get("sha256")
    actual = sha256(pack_file)
    if expected != actual:
        raise ValueError(f"Checksum non valido per {pack_file.name}: pack rifiutato")
    dest_dir = dist / "packs"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / pack_file.name
    if pack_file.resolve() != dest.resolve():
        shutil.copy2(pack_file, dest)
    reg = _registry(dist)
    reg["packs"][name] = {
        "file": dest.name,
        "bytes": dest.stat().st_size,
        "sha256": actual,
        "enabled": True,
        "license": manifest.get("license_code", "see manifest"),
        "free": True,
    }
    _save(dist, reg)
    return reg["packs"][name]


def set_enabled(dist: Path, name: str, enabled: bool) -> dict:
    reg = _registry(dist)
    reg["packs"][name]["enabled"] = enabled
    _save(dist, reg)
    return reg["packs"][name]


def remove_pack(dist: Path, name: str) -> None:
    reg = _registry(dist)
    entry = reg["packs"].pop(name)
    f = dist / "packs" / entry["file"]
    if f.parent.resolve() != (dist / "packs").resolve() or f.name != entry["file"]:
        raise ValueError("Invalid path")
    _save(dist, reg)
    if not any(v["file"] == f.name for v in reg["packs"].values()):
        try:
            f.unlink(missing_ok=True)
        except OSError:
            reg["packs"][name] = entry
            _save(dist, reg)
            raise


def list_packs(dist: Path) -> dict:
    return _registry(dist)["packs"]
