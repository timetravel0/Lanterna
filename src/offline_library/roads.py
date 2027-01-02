"""Local OSM extracts, MVT coverage and shortest paths by distance."""

import datetime, heapq, json, math, sqlite3, tempfile, urllib.request
from pathlib import Path
from .pack_manager import sha256
from .map_pack import build_map_pack

from .catalog import REGIONS

SOURCE = REGIONS["alpine"]["url"]
DIGEST = REGIONS["alpine"]["sha256"]
CAR = set(
    "motorway trunk primary secondary tertiary unclassified residential living_street service".split()
)
FOOT = (CAR - {"motorway", "trunk"}) | {
    "path",
    "footway",
    "steps",
    "pedestrian",
    "track",
}


def region(d, url=SOURCE, digest=DIGEST, bbox=None):
    import osmium

    with tempfile.TemporaryDirectory(dir=d) as folder:
        stage = Path(folder)
        raw = stage / "source.osm.pbf"
        with urllib.request.urlopen(url, timeout=90) as response, raw.open("wb") as out:
            while chunk := response.read(1024 * 1024):
                out.write(chunk)
        if sha256(raw) != digest:
            raise ValueError("SHA-256 OSM: edizione cambiata / edition changed")

        def inside(x, y):
            return not bbox or (bbox[1] <= x <= bbox[3] and bbox[0] <= y <= bbox[2])

        places = []
        lines = []
        addresses = []
        for obj in osmium.FileProcessor(raw).with_locations():
            t = obj.tags
            if obj.is_node() and t.get("name") and (t.get("amenity") or t.get("shop")):
                x, y = obj.location.lon, obj.location.lat
                if inside(x, y):
                    places.append(
                        dict(
                            name=t["name"],
                            kind=t.get("amenity") or t.get("shop"),
                            lat=y,
                            lon=x,
                            osm_id=obj.id,
                        )
                    )
            if obj.is_node() and t.get("addr:street") and t.get("addr:housenumber"):
                x, y = obj.location.lon, obj.location.lat
                if inside(x, y):
                    addresses.append(
                        (t["addr:street"] + " " + t["addr:housenumber"], x, y)
                    )
            if not obj.is_way() or not t.get("highway"):
                continue
            if t.get("access") in ("private", "no") or t.get("area") == "yes":
                continue
            typ = t["highway"].removesuffix("_link")
            foot = typ in FOOT and t.get("foot") not in ("no", "private")
            car = typ in CAR and all(
                t.get(k) not in ("no", "private")
                for k in ("vehicle", "motor_vehicle", "motorcar")
            )
            if not (foot or car):
                continue
            direction = t.get(
                "oneway",
                "yes"
                if t.get("junction") == "roundabout" or typ == "motorway"
                else "no",
            )
            nodes = [
                (p.ref, p.lon, p.lat) if p.location.valid() else None for p in obj.nodes
            ]
            for a, b in zip(nodes, nodes[1:]):
                if a and b and inside(*a[1:]) and inside(*b[1:]):
                    lines.append((a, b, foot, car, direction))
        compile_map(stage, lines, places, url, digest, addresses)
        if not bbox:
            from .navigation import build, verify

            folder = build(stage, raw, digest)
            if folder:
                dest = d / folder.name
                if dest.exists():
                    verify(
                        dest,
                        json.loads((stage / "map-manifest.json").read_text())[
                            "routing"
                        ],
                    )
                else:
                    folder.replace(dest)
        for name in ("roads.db", "places.db", "map.svg", "map-manifest.json"):
            (stage / name).replace(d / name)


def compile_map(stage, lines, places, url, digest, addresses=()):
    import mapbox_vector_tile as mvt

    if not lines:
        raise ValueError("No roads")
    db = stage / "roads.db"
    con = sqlite3.connect(db)
    con.executescript(
        "CREATE TABLE nodes(id INTEGER PRIMARY KEY,x,y); CREATE TABLE edges(a,b,m,foot,car); CREATE TABLE tiles(z,x,y,data);"
    )
    con.execute("CREATE TABLE addresses(name,x,y)")
    con.executemany("INSERT INTO addresses VALUES (?,?,?)", addresses)
    points = {}
    tiles = {}
    for a, b, foot, car, way in lines:
        i, x, y = a
        j, u, v = b
        points[i] = (x, y)
        points[j] = (u, v)
        m = 111195 * math.hypot((x - u) * math.cos(math.radians((y + v) / 2)), y - v)
        con.executemany(
            "INSERT INTO edges VALUES (?,?,?,?,?)",
            [
                (i, j, m, foot, car and way != "-1"),
                (j, i, m, foot, car and way not in ("yes", "1", "true")),
            ],
        )

        def tile(lon, lat):
            return (
                (lon + 180) / 360 * 4096,
                (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) * 2048,
            )

        ax, ay = tile(x, y)
        bx, by = tile(u, v)
        for tx in range(int(min(ax, bx)), int(max(ax, bx)) + 1):
            for ty in range(int(min(ay, by)), int(max(ay, by)) + 1):
                coords = [
                    [(px - tx) * 4096, (py - ty) * 4096]
                    for px, py in ((ax, ay), (bx, by))
                ]
                tiles.setdefault((tx, ty), []).append(
                    dict(
                        geometry=dict(type="LineString", coordinates=coords),
                        properties={"car": bool(car)},
                    )
                )
    con.executemany(
        "INSERT INTO nodes VALUES (?,?,?)", [(i, *p) for i, p in points.items()]
    )
    for (x, y), features in tiles.items():
        blob = mvt.encode(
            dict(name="roads", features=features),
            default_options={"y_coord_down": True},
        )
        con.execute("INSERT INTO tiles VALUES (12,?,?,?)", (x, y, blob))
    con.commit()
    con.close()
    xs, ys = zip(*points.values())
    box = min(ys), min(xs), max(ys), max(xs)
    manifest = build_map_pack(stage, "OSM", box, places, keep_roads=True)
    manifest.update(
        source=url,
        date=datetime.date.today().isoformat(),
        source_sha256=digest,
        tiles=len(tiles),
    )
    manifest["files"]["roads.db"] = dict(bytes=db.stat().st_size, sha256=sha256(db))
    (stage / "map-manifest.json").write_text(json.dumps(manifest))


def route(d, start, end, mode):
    if mode not in ("foot", "car"):
        raise ValueError("Profile")
    con = sqlite3.connect(d / "roads.db")
    points = {i: (x, y) for i, x, y in con.execute("SELECT * FROM nodes")}
    adj = {}
    for i, j, m in con.execute("SELECT a,b,m FROM edges WHERE " + mode + "=1"):
        adj.setdefault(i, []).append((j, m))
    con.close()

    def snap(p):
        return min(
            adj,
            key=lambda k: math.hypot(
                (points[k][0] - p[0]) * math.cos(math.radians(p[1])),
                points[k][1] - p[1],
            ),
        )

    a, b = snap(start), snap(end)
    for input_point, node in ((start, a), (end, b)):
        x, y = points[node]
        if (
            math.hypot(
                (x - input_point[0]) * math.cos(math.radians(y)), y - input_point[1]
            )
            * 111195
            > 400
        ):
            raise ValueError("Nessuna strada vicina / Too far from roads")
    queue = [(0, a)]
    dist = {a: 0}
    prev = {}
    while queue:
        cost, i = heapq.heappop(queue)
        if i == b:
            path = [points[i]]
            while i != a:
                i = prev[i]
                path.append(points[i])
            return round(cost), path[::-1]
        if cost > dist[i]:
            continue
        for j, m in adj.get(i, []):
            if cost + m < dist.get(j, math.inf):
                dist[j] = cost + m
                prev[j] = i
                heapq.heappush(queue, (cost + m, j))
    raise ValueError("Percorso non disponibile / No route")
