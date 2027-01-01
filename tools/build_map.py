"""Build one regional map pack from OpenStreetMap (sample: Bologna centro).
Usage: build_map.py [region] [south west north east]"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.map_pack import build_map_pack, search_places
region = sys.argv[1] if len(sys.argv) > 1 else "Bologna centro (campione)"
bbox = tuple(float(x) for x in sys.argv[2:6]) if len(sys.argv) > 5 else (44.48, 11.32, 44.52, 11.38)
dist = Path(__file__).parents[1] / "dist"
m = build_map_pack(dist, region, bbox)
print(json.dumps(m, indent=2, ensure_ascii=False))
print("Esempio ricerca 'pharmacy':", search_places(dist, "pharmacy", 3))
