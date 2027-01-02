"""Paired search measurements with the same data and network blocked."""

import sys, time, statistics
from audit_queries import root, search_all, CASES
from check_paraphrases import cases
from semantic_cases import CASES as fresh
from offline_library.semantic import status


def offline(event, args):
    if event in ("socket.connect", "socket.sendto", "socket.getaddrinfo"):
        raise RuntimeError("No network")


sys.addaudithook(offline)
d = root / "dist"
for name, suite in [("audit", CASES), ("paraphrases", cases), ("new", fresh)]:
    for enabled in (False, True):
        results = []
        elapsed = []
        for q, target in suite:
            start = time.perf_counter()
            ids = [r["id"] for r in search_all(d, q, 3, semantic=enabled)]
            elapsed.append((time.perf_counter() - start) * 1000)
            results.append(ids.index(target) + 1 if target in ids else 0)
        print(
            name,
            enabled,
            len(suite),
            "top1",
            results.count(1),
            "top3",
            sum(bool(r) for r in results),
            "median_ms",
            round(statistics.median(elapsed), 1),
            "max_ms",
            round(max(elapsed), 1),
        )
        if enabled and status(d) != "hybrid":
            raise RuntimeError("Hybrid disabled")
