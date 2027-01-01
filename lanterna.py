#!/usr/bin/env python3
"""Lanterna entrypoint — one command, no account, works offline.

lanterna                 open Lanterna on this computer
lanterna --lan           also serve phone/tablet on the home Wi-Fi
                         with a pairing code shown here
lanterna --data DIR      where packs/vault live (default ./dist)
"""

import argparse, secrets, sys, webbrowser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from offline_library import __version__
from offline_library.server import lan_ip, make_server


def main() -> None:
    ap = argparse.ArgumentParser(
        prog="lanterna",
        description="Lanterna — biblioteca di casa offline, gratis e open source",
    )
    ap.add_argument(
        "--lan",
        action="store_true",
        help="serve anche telefono/tablet sul Wi-Fi di casa",
    )
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument(
        "--data",
        type=Path,
        default=(
            Path(sys.executable) if getattr(sys, "frozen", False) else Path(__file__)
        ).parent
        / "dist",
    )
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()
    args.data.mkdir(parents=True, exist_ok=True)
    code = f"{secrets.randbelow(900000) + 100000}" if args.lan else None
    print(f"Lanterna v{__version__} · gratis · open source GPL-3.0", flush=True)
    print(f"Su questo computer:  http://127.0.0.1:{args.port}", flush=True)
    if args.lan:
        print(
            f"Telefono/tablet:     http://{lan_ip()}:{args.port}/?code={code}",
            flush=True,
        )
        print(
            f"Codice abbinamento:  {code}  (solo rete di casa, non condividere fuori)",
            flush=True,
        )
    server = make_server(args.data, args.port, lan=args.lan, pairing_code=code)
    if not args.no_browser:
        webbrowser.open(
            f"http://127.0.0.1:{args.port}/" + (f"?code={code}" if code else "")
        )
    server.serve_forever()


if __name__ == "__main__":
    main()
