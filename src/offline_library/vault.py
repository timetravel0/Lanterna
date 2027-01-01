"""Personal vault module — home documents, local only.

Purpose: index the family's own manuals, warranties and useful notes
so they are searchable offline beside the library.
Privacy: files never leave this computer; the vault folder is chosen
by the user and is never committed, uploaded or shared.
Inputs: .txt/.md files in the vault folder. Outputs: vault.db FTS5.
PDF text and optional local Tesseract OCR.
"""

import sqlite3
from .private_files import extract, IMAGES
from pathlib import Path

TEXT_SUFFIXES = {".txt", ".md", ".markdown", ".csv"}


def index_vault(vault_dir: Path, dist: Path) -> dict:
    vault_dir.mkdir(parents=True, exist_ok=True)
    dist.mkdir(parents=True, exist_ok=True)
    db = dist / "vault.db"
    stage = db.with_suffix(".partial")
    stage.unlink(missing_ok=True)
    con = sqlite3.connect(stage)
    con.execute("CREATE VIRTUAL TABLE vault USING fts5(title, body, path)")
    count = 0
    skipped = []
    for f in sorted(vault_dir.rglob("*")):
        if (
            f.is_file()
            and not f.is_symlink()
            and f.suffix.lower() in TEXT_SUFFIXES | IMAGES | {".pdf"}
        ):
            try:
                body = extract(f)[:200000]
                if not body.strip():
                    raise ValueError("Empty")
            except Exception:
                skipped.append(f.name)
                continue
            con.execute(
                "INSERT INTO vault VALUES (?,?,?)",
                (
                    f.stem.replace("-", " ").replace("_", " "),
                    body,
                    str(f.relative_to(vault_dir)),
                ),
            )
            count += 1
    con.commit()
    con.close()
    stage.replace(db)
    return {"skipped": skipped, "documents": count, "db": str(db), "local_only": True}


def search_vault(dist: Path, query: str, limit: int = 10) -> list[dict]:
    db = dist / "vault.db"
    if not db.exists():
        return []
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    rows = con.execute(
        "SELECT title, body, path FROM vault WHERE vault MATCH ? LIMIT ?",
        (" OR ".join(f'"{t}"' for t in query.split()), limit),
    ).fetchall()
    con.close()
    return [
        {
            "id": f"vault-{r['path']}",
            "title": r["title"],
            "body": r["body"][:600],
            "area": "Documenti di casa",
            "origin": "vault",
            "source": f"Vault personale locale · {r['path']}",
            "license": "privato",
        }
        for r in rows
    ]
