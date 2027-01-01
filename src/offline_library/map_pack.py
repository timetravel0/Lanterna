"""Regional map pack module (OpenStreetMap, ODbL).

Purpose: one offline region — useful places searchable without internet
and a self-contained SVG map with attribution always visible.
Inputs: bounding box + region name. Outputs: places.db (SQLite FTS5),
map.svg, manifest entry. Residual: vector tiles/routing come later;
this proves places + rendering + attribution at regional scale.
"""

import datetime, hashlib, html, json, sqlite3, urllib.parse, urllib.request
from pathlib import Path

UA = {
    "User-Agent": "Lanterna/0.4 (free open-source offline library; https://github.com/timetravel0/Lanterna)"
}
AMENITIES = "pharmacy|hospital|clinic|police|fire_station|school|library|marketplace|fuel|drinking_water"


def fetch_places(bbox: tuple[float, float, float, float]) -> list[dict]:
    s, w, n, e = bbox
    query = (
        f'[out:json][timeout:60];(node[amenity~"^({AMENITIES})$"][name]({s},{w},{n},{e});'
        f'node[shop~"^(supermarket|bakery|chemist)$"][name]({s},{w},{n},{e}););out body 400;'
    )
    req = urllib.request.Request(
        "https://overpass-api.de/api/interpreter",
        data=urllib.parse.urlencode({"data": query}).encode(),
        headers=UA,
    )
    with urllib.request.urlopen(req, timeout=90) as r:
        data = json.loads(r.read().decode("utf-8"))
    places = []
    for el in data.get("elements", []):
        tags = el.get("tags", {})
        if not tags.get("name") or "lat" not in el:
            continue
        places.append(
            {
                "name": tags["name"],
                "kind": tags.get("amenity") or tags.get("shop") or "place",
                "lat": el["lat"],
                "lon": el["lon"],
                "osm_id": el.get("id"),
            }
        )
    return places


def build_map_pack(
    dist: Path, region: str, bbox, places: list[dict] | None = None, keep_roads=False
) -> dict:
    dist.mkdir(parents=True, exist_ok=True)
    places = fetch_places(bbox) if places is None else places
    db = dist / "places.db"
    if db.exists():
        db.unlink()
    con = sqlite3.connect(db)
    con.execute("CREATE VIRTUAL TABLE places USING fts5(name, kind, lat, lon, osm_id)")
    con.executemany(
        "INSERT INTO places VALUES (?,?,?,?,?)",
        [
            (p["name"], p["kind"], str(p["lat"]), str(p["lon"]), str(p["osm_id"]))
            for p in places
        ],
    )
    con.commit()
    con.close()
    svg = render_svg(region, bbox, places)
    (dist / "map.svg").write_text(svg,encoding="utf-8")
    manifest = {
        "date": datetime.date.today().isoformat(),
        "source": "https://overpass-api.de/api/interpreter",
        "region": region,
        "bbox": bbox,
        "places": len(places),
        "license": "ODbL 1.0",
        "attribution": "© OpenStreetMap contributors",
        "files": {
            f.name: {
                "bytes": f.stat().st_size,
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            }
            for f in (db, dist / "map.svg")
        },
    }
    (dist / "map-manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),encoding="utf-8"
    )
    if not keep_roads:
        (dist / "roads.db").unlink(missing_ok=True)
    return manifest


def render_svg(region: str, bbox, places: list[dict]) -> str:
    s, w, n, e = bbox
    W, H = 800, 600
    colors = {
        "pharmacy": "#22c55e",
        "hospital": "#ef4444",
        "clinic": "#f97316",
        "police": "#3b82f6",
        "fire_station": "#dc2626",
        "school": "#a855f7",
        "library": "#eab308",
        "supermarket": "#06b6d4",
    }
    dots = []
    for p in places:
        x = (p["lon"] - w) / (e - w) * W
        y = H - (p["lat"] - s) / (n - s) * H
        c = colors.get(p["kind"], "#f5b942")
        dots.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{c}"><title>{html.escape(p["name"])} ({html.escape(p["kind"])})</title></circle>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Mappa offline {html.escape(region)}">'
        f'<rect width="{W}" height="{H}" fill="#101a2e"/>'
        + "".join(dots)
        + f'<text x="16" y="34" fill="#f6f1e7" font-family="system-ui" font-size="24" font-weight="700">{html.escape(region)} — mappa offline</text>'
        + f'<text x="16" y="{H - 16}" fill="#aeb9cf" font-family="system-ui" font-size="15">© OpenStreetMap contributors · ODbL · {len(places)} luoghi utili</text></svg>'
    )


def search_places(dist: Path, query: str, limit: int = 10) -> list[dict]:
    db = dist / "places.db"
    if not db.exists():
        return []
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    rows = con.execute(
        "SELECT name,kind,lat,lon FROM places WHERE places MATCH ? LIMIT ?",
        (" OR ".join(f'"{t}"' for t in query.split()), limit),
    ).fetchall()
    con.close()
    return [dict(r, origin="mappa", source="OpenStreetMap · ODbL") for r in rows]
