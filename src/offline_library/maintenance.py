"""Only called from the local, origin-checked setup handler."""

from .pack_manager import list_packs, sha256
from .pack_catalog import download_pack, CATALOG
from .updates import rollback, check


def execute(d, action, key, report):
    if action in ("semantic-install", "semantic-disable"):
        from .semantic import install, disable

        return install(d, report) if action == "semantic-install" else disable(d)
    if action == "check":
        return check(d)
    packs = list_packs(d)
    if action == "verify":
        result = {}
        for k, p in packs.items():
            report(k)
            f = d / "packs" / p["file"]
            result[k] = (
                "OK" if f.is_file() and sha256(f) == p["sha256"] else "Ripara / Repair"
            )
        return result
    if key not in packs or key not in CATALOG:
        raise ValueError("Pack")
    if action in ("enable", "disable"):
        from .pack_manager import set_enabled

        return set_enabled(d, key, action == "enable")["enabled"]
    if action == "remove":
        from .pack_manager import remove_pack

        remove_pack(d, key)
        return key
    if action == "rollback":
        return rollback(d, key)["file"]
    if action == "update":
        return download_pack(d, key, lambda b: report(f"{key} · {b / 1e6:.1f} MB"))[
            "file"
        ]
    raise ValueError("Action")


def page(d):
    from pathlib import Path
    import html, shutil

    from .semantic import status

    rows = []
    for key, p in list_packs(d).items():
        if key not in CATALOG:
            continue
        title = html.escape(CATALOG[key]["title"])
        name = html.escape(p["file"])
        lic = html.escape(CATALOG[key]["license"])
        back = (
            f"""<button onclick="run('rollback','{key}')">Ripristina / Rollback</button>"""
            if p.get("previous")
            else ""
        )
        action, label = (
            ("disable", "Disattiva / Disable")
            if p.get("enabled")
            else ("enable", "Attiva / Enable")
        )
        rows.append(
            f"""<article>{title}<small>{name} · {lic}</small><button onclick="run('update','{key}')">Aggiorna o ripara / Update or repair</button> {back}<button onclick="run('{action}','{key}')">{label}</button><button onclick="if(confirm('Rimuovere questa edizione locale? / Remove this local edition?'))run('remove','{key}')">Rimuovi / Remove</button></article>"""
        )
    return (
        Path(__file__)
        .with_name("maintenance.html")
        .read_text(encoding="utf8")
        .replace("SEMANTIC_STATUS", status(d))
        .replace("ROWS", "".join(rows))
        .replace("FREE_MB", str(shutil.disk_usage(d).free // 1000000))
    )
