"""Read only local vector tiles and public place data. No GPS logging."""

from contextlib import closing
import sqlite3, json, math
from .navigation import directions, graph, engine


def query(d, path, p):
    if path == "/path":
        coords = [float(p[k][0]) for k in ("x", "y", "u", "v")]
        if not all(
            math.isfinite(x) and abs(x) <= limit
            for x, limit in zip(coords, [180, 90, 180, 90])
        ):
            raise ValueError("Bounds")
        return directions(d, coords[:2], coords[2:], p["mode"][0])
    with closing(sqlite3.connect(d / "roads.db")) as db:
        if path == "/tile":
            import mapbox_vector_tile as mvt

            x, y = int(p["x"][0]), int(p["y"][0])
            row = db.execute(
                "SELECT data FROM tiles WHERE z=12 AND x=? AND y=?", (x, y)
            ).fetchone()
            if not row:
                return []
            layer = mvt.decode(row[0], default_options={"y_coord_down": True})["roads"]
            return [
                [
                    int(f["properties"]["car"]),
                    *f["geometry"]["coordinates"][0],
                    *f["geometry"]["coordinates"][-1],
                ]
                for f in layer["features"]
                if f["geometry"]["type"] == "LineString"
            ]
        tiles = db.execute("SELECT x,y FROM tiles WHERE z=12").fetchall()
        addresses = []
        if db.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='addresses'"
        ).fetchone():
            addresses = db.execute(
                "SELECT name,x,y FROM addresses ORDER BY name"
            ).fetchall()
    with closing(sqlite3.connect(d / "places.db")) as con:
        places = con.execute(
            "SELECT name,CAST(lon AS REAL),CAST(lat AS REAL),kind FROM places ORDER BY name"
        ).fetchall()
    return dict(
        routing="Valhalla" if graph(d) and engine() else "Lanterna Basic",
        tiles=tiles,
        places=places,
        addresses=addresses,
        bbox=json.loads((d / "map-manifest.json").read_text())["bbox"],
    )
