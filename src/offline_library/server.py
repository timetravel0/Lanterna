"""Reader server module (stdlib only, offline by construction).

Purpose: Lanterna UI on this computer, and on the home network when
explicitly enabled with a pairing code. Badge visible, HiddenBytes
splash with worlds.hiddenbytes.dev link at the bottom, map view.
Inputs: dist folder, port, lan flag, pairing code.
Outputs: HTML search page, /health.json, /map.svg. No external requests.
Residual: HTTPS on LAN and native app shell come later.
"""

import html, json, secrets, socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from . import __version__
from .setup import Setup
from .semantic import status as search_status
from .reader import read, link
from .reading import diagram, CONTROLS
from .search import search_all
from .pack_catalog import PRESETS, catalog_status, estimate_mb


def render(dist: Path, query: str = "", private=True, kids=False, code=None) -> str:
    results = search_all(dist, query, private=private) if query and not kids else []
    if kids:
        from .guides import GUIDES
        from .content import DOCUMENTS

        results = [
            vars(doc)
            for doc in DOCUMENTS + GUIDES
            if doc.area in ("Scuola", "School", "Bambini/Scuola", "Kids/School")
            and query.casefold() in (doc.title + " " + doc.body).casefold()
        ]

    def heading(r):
        title = html.escape(r["title"])
        if "pack" in r:
            url = html.escape(link(r["pack"], r["id"], code))
            return f'<a href="{url}">{title}</a>'
        return title

    items = "".join(
        f"<article><h2>{heading(r)}</h2>"
        f"<p>{html.escape(r.get('body', ''))}</p>{diagram(r.get('id'))}"
        f"<small>{html.escape(r.get('area', ''))} · {html.escape(r.get('source', ''))} · "
        f"{html.escape(r.get('license', ''))} · {html.escape(r.get('origin', ''))}</small></article>"
        for r in results
    ) or (
        "<p>Nessun risultato / No results.</p>"
        if query
        else "<p>Cerca in italiano o inglese: scottatura, tubo che perde, pane senza forno, farmacia.</p><p><a href='/packs'>Scegli cosa scaricare (pack)</a></p>"
        + (
            '<p><a href="/map.svg">Apri la mappa regionale offline</a></p>'
            if (dist / "map.svg").exists()
            else ""
        )
    )
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lanterna — libreria offline</title>
<style>body{{font-family:system-ui;margin:0;background:#0b1220;color:#f4f6fb}}
main{{max-width:760px;margin:auto;padding:24px}}input{{width:100%;padding:14px;font-size:18px;border-radius:12px;border:0}}
article{{background:#16213a;border-radius:14px;padding:16px;margin:14px 0}}small{{color:#aeb9cf}}
.badge{{display:inline-block;background:#f5b942;color:#201503;font-weight:700;padding:4px 10px;border-radius:999px}}
footer{{text-align:center;padding:28px}}a{{color:#93c5fd}}</style></head><body><main>
<p class="badge">LANTERNA v{__version__} · gratis · open source GPL-3.0</p>
<h1>Lanterna · la biblioteca di casa</h1>
<small>Ricerca / Search · {search_status(dist)}</small>
{CONTROLS}<form><input name="q" value="{html.escape(query)}" placeholder="Una domanda, Wi-Fi spento…" autofocus></form>
{items}</main>
<footer><strong>HiddenBytes</strong><br><a href="https://worlds.hiddenbytes.dev">worlds.hiddenbytes.dev</a></footer>
</body></html>"""


def render_packs(dist: Path) -> str:
    rows = "".join(
        f"<article><h2>{'✓ ' if r['installed'] else ''}{html.escape(r['title'])}</h2>"
        f"<small>{r['key']} · ~{r['approx_mb']} MB · {r.get('area', '')}/{r.get('lang', '')} · "
        f"{html.escape(r['license'])} · {'installato' if r['installed'] else 'da scaricare: python tools/choose_packs.py --packs ' + r['key']}</small></article>"
        for r in catalog_status(dist)
    )
    presets = "".join(
        f"<p><strong>{name}</strong> ~{estimate_mb(p['packs'])} MB — {html.escape(p['title'])}</p>"
        for name, p in PRESETS.items()
    )
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Lanterna — pack</title>
<style>body{{font-family:system-ui;margin:0;background:#0b1220;color:#f4f6fb}}
main{{max-width:760px;margin:auto;padding:24px}}article{{background:#16213a;border-radius:14px;padding:14px;margin:12px 0}}
small{{color:#aeb9cf}}a{{color:#93c5fd}}footer{{text-align:center;padding:28px}}</style></head><body><main>
<h1>Scegli cosa scaricare</h1><p>Ogni pack è gratis, con licenza e dimensione dichiarate.
Scelta granulare o preset, poi checksum verificato a download finito.</p>{presets}{rows}
<p><a href="/">Torna alla ricerca</a></p></main>
<footer><strong>HiddenBytes</strong><br><a href="https://worlds.hiddenbytes.dev">worlds.hiddenbytes.dev</a></footer>
</body></html>"""


def lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("192.168.1.1", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return "127.0.0.1"


def make_server(
    dist: Path, port: int = 8765, lan: bool = False, pairing_code: str | None = None
) -> ThreadingHTTPServer:
    host = "0.0.0.0" if lan else "127.0.0.1"
    setup = Setup(dist)

    class Handler(BaseHTTPRequestHandler):
        def _authorised(self, params) -> bool:
            if not lan or not pairing_code:
                return True
            given = params.get("code", [""])[0] or self.headers.get(
                "X-Lanterna-Code", ""
            )
            return secrets.compare_digest(given, pairing_code)

        def do_POST(self):
            origin = "http://127.0.0.1:" + str(self.server.server_port)
            if (
                lan
                or self.path != "/setup"
                or self.headers.get("Origin") != origin
                or self.headers.get("Host") != origin[7:]
                or self.headers.get("Content-Type") != "application/json"
            ):
                return self.send_error(403)
            try:
                size = int(self.headers.get("Content-Length", 0))
                if not 0 < size < 8192:
                    return self.send_error(413)
                setup.start(json.loads(self.rfile.read(size)))
            except (TypeError, ValueError, KeyError) as ex:
                msg = str(ex).encode()
                self.send_response(400)
                self.end_headers()
                self.wfile.write(msg)
                return
            self.send_response(202)
            self.end_headers()

        def do_GET(self):
            if not lan and self.headers.get("Host") not in (
                f"127.0.0.1:{self.server.server_port}",
                f"localhost:{self.server.server_port}",
            ):
                return self.send_error(403)
            parsed = urlparse(self.path)
            params = parse_qs(parsed.query)
            if parsed.path == "/health.json":
                body = json.dumps(
                    {
                        "name": "lanterna",
                        "version": __version__,
                        "status": "ok",
                        "core_ready": setup.ok,
                        "lan": lan,
                    }
                ).encode()
                ctype = "application/json"
            elif not self._authorised(params):
                body = (
                    "<h1>Lanterna</h1><p>Serve il codice di abbinamento mostrato "
                    "sul computer di casa: aggiungi ?code=CODICE all'indirizzo.</p>"
                ).encode()
                ctype = "text/html; charset=utf-8"
                self.send_response(401)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            elif parsed.path == "/read":
                try:
                    body, ctype = read(dist, params, pairing_code if lan else None)
                except (KeyError, ValueError, IndexError, OSError, RuntimeError):
                    return self.send_error(
                        404, "Contenuto non disponibile / Content unavailable"
                    )
            elif not lan and parsed.path == "/progress":
                body = json.dumps(setup.state).encode()
                ctype = "application/json"
            elif not lan and (parsed.path == "/setup" or not setup.ok):
                body = setup.page().encode()
                ctype = "text/html; charset=utf-8"
            elif not setup.ok:
                body = b"Lanterna: setup locale / local setup"
                ctype = "text/plain"
            elif parsed.path in ("/games/order", "/games/pairs"):
                body = Path(__file__).with_name("games.html").read_bytes()
                ctype = "text/html; charset=utf-8"
            elif (
                parsed.path in ("/routes", "/atlas", "/tile", "/path")
                and (dist / "roads.db").exists()
            ):
                if parsed.path == "/routes":
                    body = Path(__file__).with_name("map.html").read_bytes()
                    ctype = "text/html; charset=utf-8"
                else:
                    from .atlas import query

                    try:
                        body = json.dumps(
                            query(dist, parsed.path, params), separators=(",", ":")
                        ).encode()
                    except (ValueError, KeyError, IndexError, OverflowError):
                        body = b'{"error":"Percorso non disponibile / No route"}'
                    ctype = "application/json"
            elif parsed.path == "/packs":
                if lan:
                    body = render_packs(dist).encode()
                else:
                    from .maintenance import page as management

                    body = management(dist).encode()
                ctype = "text/html; charset=utf-8"
            elif parsed.path == "/map.svg" and (dist / "map.svg").exists():
                body = (dist / "map.svg").read_bytes()
                ctype = "image/svg+xml"
            else:
                prefs = dist / "settings.json"
                cfg = json.loads(prefs.read_text()) if prefs.exists() else {}
                kids = "kids" in params
                page = render(
                    dist,
                    params.get("q", [""])[0],
                    private=not lan and not kids and cfg.get("vault", True),
                    kids=kids,
                    code=pairing_code if lan else None,
                )
                if kids:
                    page = page.replace(
                        "<form>", '<form><input type="hidden" name="kids" value="1">'
                    )
                if cfg.get("lang") == "en":
                    page = (
                        page.replace('<html lang="it">', '<html lang="en">')
                        .replace("la biblioteca di casa", "your home library")
                        .replace(
                            "Una domanda, Wi-Fi spento…", "Ask a question offline…"
                        )
                    )
                for game, label in [("order", "In ordine"), ("pairs", "Coppie")]:
                    if game in cfg.get("games", []):
                        page = page.replace(
                            "</main>",
                            f'<p><a href="/games/{game}">HiddenBytes · {label}</a></p></main>',
                        )
                if not lan:
                    page = page.replace(
                        "</main>", '<a href="/setup">Configura / Setup</a></main>'
                    )
                if (dist / "roads.db").exists():
                    page = page.replace(
                        "</main>",
                        '<p><a href="/routes">Percorsi / Routes · © OpenStreetMap contributors</a></p></main>',
                    )
                if lan:
                    page = (
                        page.replace(
                            "<form>",
                            f'<form><input type="hidden" name="code" value="{pairing_code}">',
                        )
                        .replace("href='/packs'", f'href="/packs?code={pairing_code}"')
                        .replace(
                            'href="/map.svg"', f'href="/map.svg?code={pairing_code}"'
                        )
                    )
                    for link in (
                        "/routes",
                        "/games/order",
                        "/games/pairs",
                        "?kids=1",
                        "?",
                    ):
                        page = page.replace(
                            f'href="{link}"',
                            f'href="{link}'
                            + ("&" if "=" in link else "" if link == "?" else "?")
                            + f'code={pairing_code}"',
                        )
                body = page.encode()
                ctype = "text/html; charset=utf-8"
            self.send_response(200)
            if parsed.path == "/read":
                self.send_header(
                    "Content-Security-Policy",
                    "default-src 'none'; img-src 'self'; media-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
                )
                self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    return ThreadingHTTPServer((host, port), Handler)


def serve(
    dist: Path, port: int = 8765, lan: bool = False, pairing_code: str | None = None
) -> None:
    make_server(dist, port, lan, pairing_code).serve_forever()
