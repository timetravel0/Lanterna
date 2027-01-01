"""Load trusted local catalogue metadata, never executable extensions."""

import json, re, sys, warnings
from pathlib import Path

BUNDLED = Path(__file__).with_name("catalog.json")
ROOT = (
    Path(sys.executable).parent
    if getattr(sys, "frozen", False)
    else Path(__file__).resolve().parents[2]
)


def validate(data):
    def require(condition):
        if not condition:
            raise ValueError("Catalog schema")

    def label(s):
        require(isinstance(s, str) and 0 < len(s) <= 200 and not re.search(r"[<>&]", s))

    require(data["schema"] == 1)
    packs, presets, regions = (data[k] for k in ("packs", "presets", "regions"))
    for group in (packs, presets, regions):
        require(isinstance(group, dict) and 0 < len(group) <= 500)
        for key in group:
            require(
                re.fullmatch("[a-z][a-z0-9-]{0,63}", key)
                and key not in ("sample", "constructor", "prototype")
            )
    for v in packs.values():
        for k in ("title", "area", "lang"):
            label(v[k])
        require(re.fullmatch("[a-z0-9_]+", v["category"]))
        require(re.fullmatch("[a-zA-Z0-9_.-]+", v["prefix"]))
        require(type(v["approx_mb"]) == int and v["approx_mb"] > 0)
        require(
            v["license"]
            in ("CC BY-SA 4.0", "CC BY-SA (version by post date)", "CC BY 4.0", "CC0")
        )
    require("casa" in presets and "leggera" in presets and "alpine" in regions)
    for v in [*presets.values(), *regions.values()]:
        require(isinstance(v["labels"], list) and len(v["labels"]) == 2)
        for s in v["labels"]:
            label(s)
    for v in presets.values():
        label(v["title"])
        keys = v["packs"]
        require(
            isinstance(keys, list)
            and len(keys) == len(set(keys))
            and set(keys) <= packs.keys()
        )
    for v in regions.values():
        require(
            re.fullmatch(
                r"https://download\.geofabrik\.de/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+\.osm\.pbf",
                v["url"],
            )
        )
        require(re.fullmatch("[0-9a-f]{64}", v["sha256"]))
    return data


def load(path):
    return validate(json.loads(path.read_text(encoding="utf8")))


def choose(path):
    if path.exists():
        try:
            return load(path)
        except (ValueError, TypeError, KeyError, OSError) as exc:
            warnings.warn(f"Catalogo locale ignorato: {exc}")
    return load(BUNDLED)


DATA = choose(ROOT / "lanterna-catalog.json")
REGIONS = DATA["regions"]
