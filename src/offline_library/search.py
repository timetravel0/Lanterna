"""Unified search module.

Purpose: one search across curated SQLite pack and ZIM archives (libzim).
Inputs: query text, dist folder. Outputs: ranked results with source/license.
Residual: synonym IT/EN mapping is a small spike table, to grow from gate data.
"""

import re, sqlite3
from pathlib import Path

SYNONYMS = {
    "scottatura": ["ustione", "burn"],
    "ustione": ["scottatura", "burn"],
    "tubo": ["pipe", "perde", "leaking"],
    "perde": ["leaking", "tubo"],
    "pane": ["bread", "forno"],
    "forno": ["oven", "pane"],
    "acqua": ["water"],
    "bici": ["bicycle", "foratura"],
}


def _terms(query: str) -> list[str]:
    words = re.findall(r"[a-zàèéìòù0-9]+", query.lower())
    out = list(words)
    for w in words:
        out += SYNONYMS.get(w, [])
    return list(dict.fromkeys(out))


def search_sqlite(db: Path, query: str, limit: int = 10) -> list[dict]:
    terms = _terms(query)
    if not terms:
        return []
    match = " OR ".join(f'"{t}"' for t in terms)
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    rows = con.execute(
        "SELECT id,title,lang,area,kind,body,source,license,date,bm25(docs) AS rank "
        "FROM docs WHERE docs MATCH ? ORDER BY rank LIMIT ?",
        (match, limit),
    ).fetchall()
    con.close()
    # Practical guides first for how-to intent, then bm25.
    howto = any(
        w in query.lower()
        for w in ("come", "how", "perde", "leaking", "trattare", "treat")
    )
    results = [dict(r, origin="core") for r in rows]
    if howto:
        results.sort(key=lambda r: (r["kind"] not in ("guida", "guide"), r["rank"]))
    return results


def search_zim(zim: Path, query: str, limit: int = 10) -> list[dict]:
    from libzim.reader import Archive
    from libzim.search import Searcher, Query

    archive = Archive(str(zim))
    if not archive.has_fulltext_index:
        return []
    search = Searcher(archive).search(Query().set_query(query))
    results = []
    for hit in search.get_results(0, limit):
        results.append(
            {
                "id": hit.path,
                "title": hit.title,
                "body": hit.snippet,
                "origin": "zim",
                "source": "ZIM pack (libzim)",
                "license": "see manifest",
            }
        )
    return results


def search_all(dist: Path, query: str, limit: int = 10, private=True) -> list[dict]:
    db = dist / "core.db" if (dist / "core.db").exists() else dist / "core-sample.db"
    core = search_sqlite(db, query, limit)
    seen = {r["id"] for r in core}
    zim = []
    from .pack_manager import list_packs

    zim_files = [("sample", dist / "sample.zim", {})] + [
        (k, dist / "packs" / e["file"], e)
        for k, e in list_packs(dist).items()
        if e.get("enabled") and e["file"].endswith(".zim")
    ]
    for key, zf, entry in zim_files:
        if zf.exists():
            try:
                for r in search_zim(zf, query, limit):
                    if key == "sample" and r["id"] in seen:
                        continue
                    r.update(
                        pack=key,
                        source=entry.get("title", key),
                        license=entry.get("license", "CC BY-SA 4.0"),
                    )
                    zim.append(r)
            except (RuntimeError, OSError, ValueError):
                continue
    try:
        from .map_pack import search_places
        from .vault import search_vault

        extra = (search_vault(dist, query, 3) if private else []) + [
            {
                "id": f"place-{r['name']}",
                "title": r["name"],
                "body": r["kind"],
                "area": "Mappa",
                "origin": "mappa",
                "source": r["source"],
                "license": "ODbL",
            }
            for r in search_places(dist, query, 3)
        ]
    except Exception:
        extra = []
    return (core + zim + extra)[:limit]
