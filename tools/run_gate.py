"""Gate: real questions IT/EN must find the right guide in top 3, offline."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.search import search_all

DIST = Path(__file__).parents[1] / "dist"
CASES = [
    ("come trattare una scottatura", "guida-ustione"),
    ("how to treat a burn", "guide-burn"),
    ("tubo che perde sotto il lavello", "guida-tubo"),
    ("leaking pipe under sink", "guide-leaking-pipe"),
    ("pane senza forno", "guida-pane"),
    ("bread without oven", "guide-bread"),
    ("quanta acqua tenere in casa", "guida-acqua"),
    ("fotosintesi bambini", "guida-fotosintesi"),
    ("photosynthesis simple", "guide-photosynthesis"),
    ("foratura bici camera aria", "guida-bici"),
    ("mappa bussola orientarsi", "guida-mappa"),
    ("acqua water dizionario", "dizionario-acqua"),
]
ok, start = 0, time.perf_counter()
for query, expected in CASES:
    top = [r["id"] for r in search_all(DIST, query, 3)]
    passed = expected in top
    ok += passed
    print(f"{'PASS' if passed else 'FAIL'}  {query!r} -> {top} (atteso {expected})")
elapsed = time.perf_counter() - start
print(f"\nGate domande: {ok}/{len(CASES)} nei primi 3 · {elapsed:.2f}s totali · media {elapsed/len(CASES)*1000:.0f} ms/query")
sys.exit(0 if ok == len(CASES) else 1)
