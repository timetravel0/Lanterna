"""Commit an immutable edition by atomic registry swap."""

import datetime, json, urllib.request
from . import pack_manager as pm, __version__


def record(d, reg, key, entry, action):
    reg["packs"][key] = entry
    reg.setdefault("changes", []).append(
        dict(
            key=key,
            action=action,
            file=entry["file"],
            at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        )
    )
    pm._save(d, reg)
    return entry


def activate(d, key, stage, digest, url, info):
    if pm.sha256(stage) != digest:
        raise ValueError("SHA-256 mismatch")
    reg = pm._registry(d)
    old = reg["packs"].get(key)
    target = d / "packs" / stage.name
    target.parent.mkdir(parents=True, exist_ok=True)
    if old and old["file"] == stage.name and old["sha256"] != digest:
        raise ValueError("Edition changed in place")
    if stage != target:
        stage.replace(target)
    entry = dict(
        file=target.name,
        filename=target.name,
        enabled=True,
        sha256=digest,
        bytes=target.stat().st_size,
        source_url=url,
        free=True,
        title=info["title"],
        license=info["license"],
        date=datetime.date.today().isoformat(),
    )
    if old:
        entry["previous"] = (
            old.get("previous")
            if old["file"] == target.name
            else {k: v for k, v in old.items() if k != "previous"}
        )
    return record(d, reg, key, entry, "install")


def rollback(d, key):
    reg = pm._registry(d)
    current = reg["packs"][key]
    prev = current.get("previous")
    if not prev or pm.sha256(d / "packs" / prev["file"]) != prev["sha256"]:
        raise ValueError("Previous edition unavailable")
    prev["previous"] = {k: v for k, v in current.items() if k != "previous"}
    return record(d, reg, key, prev, "rollback")


def check(d):
    from .pack_catalog import CATALOG, latest_file

    out = {"installed": __version__}
    try:
        with urllib.request.urlopen(
            "https://api.github.com/repos/timetravel0/Lanterna/releases/latest",
            timeout=15,
        ) as r:
            out["release"] = json.load(r)["tag_name"]
    except OSError as e:
        out["release"] = str(e)
    for key, old in pm.list_packs(d).items():
        if key in CATALOG:
            info = CATALOG[key]
            try:
                new = latest_file(info["category"], info["prefix"])
                out[key] = dict(
                    current=old["file"], latest=new, update=new > old["file"]
                )
            except OSError as e:
                out[key] = str(e)
    return out
