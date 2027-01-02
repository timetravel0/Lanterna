"""Valhalla graph built on device. No routing calls leave the local server."""

import hashlib, copy, json, math, os, re, subprocess, threading
from pathlib import Path
from .pack_manager import sha256

_lock = threading.RLock()
_active = None
_actor = None
PROFILES = {"foot": "pedestrian", "car": "auto", "bike": "bicycle"}


def engine():
    try:
        import valhalla

        return valhalla
    except (ImportError, OSError):
        return None


def config(v, folder):
    with _lock:
        cfg = copy.deepcopy(v.get_config("", folder))
    cfg["mjolnir"]["concurrency"] = 2
    cfg["mjolnir"]["tile_url"] = ""
    return cfg


def build(stage, raw, digest):
    v = engine()
    if v is None:
        return None
    folder = stage / ("routing-" + digest)
    folder.mkdir()
    cfg = stage / "routing.json"
    cfg.write_text(json.dumps(config(v, folder)))
    executable = (
        v.PYVALHALLA_DIR
        / "bin"
        / ("valhalla_build_tiles.exe" if os.name == "nt" else "valhalla_build_tiles")
    )
    env = os.environ.copy()
    if os.name == "nt":
        env["PATH"] = (
            str(v.PYVALHALLA_DIR.parent / "pyvalhalla.libs")
            + os.pathsep
            + env.get("PATH", "")
        )
    subprocess.run(
        [str(executable.resolve()), "-c", cfg.name, raw.name],
        cwd=stage,
        env=env,
        check=True,
        timeout=1800,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    tiles = {f.relative_to(folder).as_posix(): sha256(f) for f in folder.rglob("*.gph")}
    if not tiles:
        raise ValueError("Valhalla: grafo vuoto")
    manifest = stage / "map-manifest.json"
    meta = json.loads(manifest.read_text(encoding="utf8"))
    meta["routing"] = dict(
        engine="Valhalla",
        version=v.__version__,
        tiles=tiles,
        bytes=sum((folder / p).stat().st_size for p in tiles),
    )
    key = hashlib.sha256(
        json.dumps([digest, tiles], sort_keys=True).encode()
    ).hexdigest()
    meta["routing"]["key"] = key
    folder = folder.rename(stage / ("routing-" + key))
    manifest.write_text(json.dumps(meta))
    return folder


def graph(d):
    manifest = d / "map-manifest.json"
    if not manifest.is_file():
        return None
    meta = json.loads(manifest.read_text(encoding="utf8"))
    if "routing" not in meta:
        return None
    digest = meta["routing"].get("key", meta["source_sha256"])
    if not re.fullmatch("[0-9a-f]{64}", digest):
        raise ValueError("Region")
    return d / ("routing-" + digest), meta["routing"]


def verify(folder, data):
    for name, digest in data["tiles"].items():
        if (
            not re.fullmatch(r"[0-9/]+\.gph", name)
            or name.startswith("/")
            or sha256(folder / name) != digest
        ):
            raise ValueError("Integrità grafo Valhalla")


def _decode(trip, start, end):
    from valhalla.midgard.utils import decode_polyline

    leg = trip["legs"][0]
    points = decode_polyline(leg["shape"])
    if not points:
        raise ValueError("Empty route")
    for (x, y), (u, v) in ((start, points[0]), (end, points[-1])):
        if 111195 * math.hypot((x - u) * math.cos(math.radians(y)), y - v) > 400:
            raise ValueError("No road within 400 m")
    return dict(
        distance=round(trip["summary"]["length"] * 1000),
        seconds=round(trip["summary"]["time"]),
        points=points,
        steps=[
            dict(
                text=m["instruction"],
                metres=round(m["length"] * 1000),
                index=m["begin_shape_index"],
            )
            for m in leg["maneuvers"]
        ],
    )


def directions(d, start, end, mode):
    global _actor, _active
    if mode not in PROFILES:
        raise ValueError("Profile")
    with _lock:
        entry = graph(d)
        if not entry or not engine():
            if mode == "bike":
                raise ValueError("Bike requires Valhalla")
            from .roads import route

            distance, points = route(d, start, end, mode)
            return dict(
                engine="Lanterna Basic",
                distance=distance,
                points=points,
                steps=[],
                alternatives=[],
            )
        folder, meta = entry
        v = engine()
        marker = (folder.resolve(), (d / "map-manifest.json").stat().st_mtime_ns)
        try:
            if marker != _active:
                verify(folder, meta)
                _actor = v.Actor(config(v, folder))
                _active = marker
            data = _actor.route(
                dict(
                    locations=[
                        dict(lon=x, lat=y, search_cutoff=400) for x, y in (start, end)
                    ],
                    costing=PROFILES[mode],
                    language="it-IT",
                    units="kilometers",
                    alternates=1,
                )
            )
            result = _decode(data["trip"], start, end)
            result.update(
                engine="Valhalla",
                alternatives=[
                    _decode(alt["trip"], start, end)
                    for alt in data.get("alternates", [])
                ],
            )
            return result
        except (v.ValhallaError, RuntimeError, OSError) as exc:
            raise ValueError("Valhalla route unavailable") from exc
