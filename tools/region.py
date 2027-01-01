"""Compile a trusted regional Geofabrik extract or route locally."""

import sys, json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))
from offline_library.roads import region, route

d = root / "dist"
d.mkdir(exist_ok=True)
if sys.argv[1:2] == ["route"]:
    x, y, u, v = map(float, sys.argv[3:7])
    print(json.dumps(route(d, (x, y), (u, v), sys.argv[2])))
elif len(sys.argv) == 3 and sys.argv[1].startswith("https://download.geofabrik.de/"):
    region(d, *sys.argv[1:])
elif len(sys.argv) == 1:
    region(d)
else:
    sys.exit("region.py [URL SHA256] | route foot|car lon lat lon lat")
