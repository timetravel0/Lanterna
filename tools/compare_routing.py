"""Compare both engines on the same installed region. Supply lon lat lon lat."""

import argparse, statistics, sys, time
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))
from offline_library.navigation import directions, graph, engine
from offline_library.roads import route


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--data", type=Path, default=root / "dist")
    cli.add_argument("coords", type=float, nargs=4)
    args = cli.parse_args()
    if not graph(args.data) or not engine():
        cli.error("Valhalla unavailable")
    for kind in ["foot", "car", "bike"]:
        for fn in [route, directions] if kind != "bike" else [directions]:
            times = []
            for _ in range(6):
                t = time.perf_counter()
                r = fn(args.data, args.coords[:2], args.coords[2:], kind)
                times.append((time.perf_counter() - t) * 1000)
            print(
                kind,
                fn.__name__,
                r[0] if fn is route else r["distance"],
                "m",
                "first_ms",
                round(times[0], 2),
                "warm_median_ms",
                round(statistics.median(times[1:]), 2),
            )


if __name__ == "__main__":
    main()
