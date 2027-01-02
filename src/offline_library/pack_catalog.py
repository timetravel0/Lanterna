"""Free pack catalogue module — the road to a ~1 GB Core.

Purpose: discover, download and verify official Kiwix ZIM packs that
fit the Lanterna Core budget, with license and attribution declared.
Inputs: pack keys. Outputs: verified .zim files in dist/packs + registry.
Residual: torrent/mirror distribution plugs in beside HTTPS later.
"""

import hashlib, re, urllib.request
from pathlib import Path
from . import pack_manager as pm

UA = {
    "User-Agent": "Lanterna/0.6 (free open-source offline library; https://github.com/timetravel0/Lanterna)"
}
BASE = "https://lb.download.kiwix.org/zim"

from .catalog import DATA

CATALOG = DATA["packs"]
PRESETS = DATA["presets"]


def estimate_mb(keys) -> int:
    return sum(CATALOG[k]["approx_mb"] for k in keys)


def catalog_status(dist) -> list:
    installed = pm.list_packs(dist)
    rows = []
    for key, info in CATALOG.items():
        entry = installed.get(key, {})
        rows.append(
            {
                "key": key,
                **info,
                "installed": bool(entry.get("enabled")),
                "installed_mb": round(entry.get("bytes", 0) / 1e6) or None,
            }
        )
    return rows


def latest_file(category: str, prefix: str) -> str:
    req = urllib.request.Request(f"{BASE}/{category}/", headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        listing = r.read().decode("utf-8", "ignore")
    names = sorted(
        set(re.findall(rf"{re.escape(prefix)}_[0-9]{{4}}-[0-9]{{2}}\.zim", listing))
    )
    if not names:
        raise FileNotFoundError(f"Nessun file {prefix} nella lista Kiwix {category}")
    return names[-1]


def download_pack(dist: Path, key: str, progress=None) -> dict:
    info = CATALOG[key]
    filename = latest_file(info["category"], info["prefix"])
    url = f"{BASE}/{info['category']}/{filename}"
    dest_dir = dist / "packs"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / filename
    with urllib.request.urlopen(
        urllib.request.Request(url + ".sha256", headers=UA), timeout=45
    ) as r:
        digest, remote = r.read(1024).decode().split()
    if remote.lstrip("*") != filename or not re.fullmatch("[a-fA-F0-9]{64}", digest):
        raise ValueError("Kiwix checksum")
    from .updates import activate

    if dest.exists() and pm.sha256(dest) == digest:
        return activate(dist, key, dest, digest, url, info)
    from .transfer import fetch

    stage = dest_dir / ".partial" / digest / filename
    fetch(url, stage, digest, UA, progress)
    return activate(dist, key, stage, digest, url, info)


def core_total_bytes(dist: Path) -> int:
    from .navigation import graph

    entry = graph(dist)
    total = entry[1]["bytes"] if entry else 0
    if (dist / "semantic" / "enabled").exists():
        total += sum(
            f.stat().st_size for f in (dist / "semantic").iterdir() if f.is_file()
        )
    for name in ("core.db", "places.db", "roads.db", "map.svg"):
        f = dist / name
        if f.exists():
            total += f.stat().st_size
    for entry in pm.list_packs(dist).values():
        if entry.get("enabled"):
            total += entry.get("bytes", 0)
    return total
