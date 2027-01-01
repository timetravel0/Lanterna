"""Pack builder module.

Purpose: build the curated Core sample as SQLite FTS5 and the same sample
as a ZIM archive via libzim, plus a license manifest with checksums.
Inputs: Document records. Outputs: dist/core-sample.db, dist/sample.zim,
dist/manifest.json. Residual: regional map tile pack not built in spike.
"""

import datetime, hashlib, html, json, sqlite3
from pathlib import Path
from . import __version__
from .content import DOCUMENTS


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_sqlite(out: Path, documents=None) -> None:
    documents = DOCUMENTS if documents is None else documents
    if out.exists():
        out.unlink()
    con = sqlite3.connect(out)
    con.execute(
        "CREATE VIRTUAL TABLE docs USING fts5(id, title, lang, area, kind, body, source, license, date)"
    )
    con.executemany(
        "INSERT INTO docs VALUES (?,?,?,?,?,?,?,?,?)",
        [
            (d.id, d.title, d.lang, d.area, d.kind, d.body, d.source, d.license, d.date)
            for d in documents
        ],
    )
    con.commit()
    con.close()


def build_zim(out: Path) -> None:
    from libzim.writer import Creator, Item, StringProvider, Hint

    class DocItem(Item):
        def __init__(self, doc):
            super().__init__()
            self.doc = doc

        def get_path(self):
            return self.doc.id

        def get_title(self):
            return self.doc.title

        def get_mimetype(self):
            return "text/html"

        def get_contentprovider(self):
            page = (
                f"<html lang='{self.doc.lang}'><head><meta charset='utf-8'>"
                f"<title>{html.escape(self.doc.title)}</title></head><body>"
                f"<h1>{html.escape(self.doc.title)}</h1><p>{html.escape(self.doc.body)}</p>"
                f"<footer>{html.escape(self.doc.source)} · {html.escape(self.doc.license)} · {self.doc.date}</footer>"
                f"</body></html>"
            )
            return StringProvider(page)

        def get_hints(self):
            return {Hint.FRONT_ARTICLE: True}

    creator = Creator(str(out)).config_indexing(True, "it")
    creator.set_mainpath(DOCUMENTS[0].id)
    with creator as c:
        c.add_metadata("Title", "Libreria offline — pack campione")
        c.add_metadata("Creator", "HiddenBytes")
        c.add_metadata("Language", "ita")
        for doc in DOCUMENTS:
            c.add_item(DocItem(doc))


def build_all(dist: Path, documents=None, core_name: str = "core-sample.db") -> dict:
    documents = DOCUMENTS if documents is None else documents
    dist.mkdir(parents=True, exist_ok=True)
    db, zim = dist / core_name, dist / "sample.zim"
    build_sqlite(db, documents)
    build_zim(zim)
    manifest = {
        "version": __version__,
        "date": datetime.date.today().isoformat(),
        "license_code": "GPL-3.0-or-later",
        "documents": len(documents),
        "packs": [
            {
                "file": db.name,
                "bytes": db.stat().st_size,
                "sha256": _sha256(db),
                "kind": "curated-core-sqlite-fts5",
            },
            {
                "file": zim.name,
                "bytes": zim.stat().st_size,
                "sha256": _sha256(zim),
                "kind": "zim-libzim",
            },
        ],
        "sources": sorted({f"{d.source} | {d.license}" for d in documents}),
        "nc_content": False,
    }
    (dist / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False),encoding="utf-8"
    )
    return manifest
