"""Local reader server module (stdlib only, offline by construction).

Purpose: judgeable spike UI on localhost / home network, badge visible,
HiddenBytes splash with worlds.hiddenbytes.dev link at the bottom.
Inputs: dist folder, port. Outputs: HTML search page. No external requests.
Residual: no vault, pack manager or map view in spike.
"""
import html, json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from . import __version__
from .search import search_all

def render(dist: Path, query: str = "") -> str:
    results = search_all(dist, query) if query else []
    items = "".join(
        f"<article><h2>{html.escape(r['title'])}</h2>"
        f"<p>{html.escape(r.get('body',''))}</p>"
        f"<small>{html.escape(r.get('area',''))} · {html.escape(r.get('source',''))} · "
        f"{html.escape(r.get('license',''))} · {html.escape(r.get('origin',''))}</small></article>"
        for r in results) or ("<p>Nessun risultato / No results.</p>" if query else
        "<p>Cerca in italiano o inglese: scottatura, tubo che perde, pane senza forno, fotosintesi.</p>")
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lanterna — libreria offline</title>
<style>body{{font-family:system-ui;margin:0;background:#0b1220;color:#f4f6fb}}
main{{max-width:760px;margin:auto;padding:24px}}input{{width:100%;padding:14px;font-size:18px;border-radius:12px;border:0}}
article{{background:#16213a;border-radius:14px;padding:16px;margin:14px 0}}small{{color:#aeb9cf}}
.badge{{display:inline-block;background:#1d4ed8;padding:4px 10px;border-radius:999px}}
footer{{text-align:center;padding:28px}}a{{color:#93c5fd}}</style></head><body><main>
<p class="badge">v{__version__} · gratis · open source GPL-3.0</p>
<h1>Lanterna · la biblioteca di casa</h1>
<form><input name="q" value="{html.escape(query)}" placeholder="Una domanda, Wi-Fi spento…" autofocus></form>
{items}</main>
<footer><strong>HiddenBytes</strong><br><a href="https://worlds.hiddenbytes.dev">worlds.hiddenbytes.dev</a></footer>
</body></html>"""

def serve(dist: Path, port: int = 8765) -> None:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            q = parse_qs(urlparse(self.path).query).get("q", [""])[0]
            body = render(dist, q).encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        def log_message(self, *args): pass
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
