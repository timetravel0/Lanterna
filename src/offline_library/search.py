"""Offline federated search across Core, active archives, local documents and places."""

import sqlite3
from pathlib import Path
from .ranking import expanded, rank, tokens, PLACES


def search_sqlite(db: Path, query: str, limit: int = 10) -> list[dict]:
    terms = expanded(query)
    if not terms:
        return []
    match = " OR ".join(f'"{t}"' for t in terms)
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    rows = con.execute(
        "SELECT id,title,lang,area,kind,body,source,license,date,bm25(docs,0,6,0,0,0,1,0,0,0) AS rank "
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


def search_all(
    dist: Path, query: str, limit: int = 10, private=True, semantic=True
) -> list[dict]:
    db = dist / "core.db" if (dist / "core.db").exists() else dist / "core-sample.db"
    depth = max(20, limit)
    core = search_sqlite(db, query, depth) if db.exists() else []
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
                for r in search_zim(zf, query, depth):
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
    from .map_pack import search_places
    from .vault import search_vault

    extra = []
    terms = " ".join(tokens(query))
    if terms and private:
        try:
            extra.extend(search_vault(dist, terms, depth))
        except sqlite3.Error:
            pass
    location = " ".join(sorted(PLACES.intersection(expanded(query)))) or terms
    if location:
        try:
            for r in search_places(dist, location, depth):
                extra.append(
                    dict(
                        id=f"place-{r['lat']}-{r['lon']}",
                        title=r["name"],
                        body=r["kind"] + " · " + str(r["lat"]) + ", " + str(r["lon"]),
                        area="Mappa",
                        origin="mappa",
                        source=r["source"],
                        license="ODbL",
                    )
                )
        except sqlite3.Error:
            pass
    lexical = rank(core + zim + extra, query, depth)
    if not semantic:
        return lexical[:limit]
    from .semantic import hybrid

    return hybrid(dist, query, lexical, limit)
