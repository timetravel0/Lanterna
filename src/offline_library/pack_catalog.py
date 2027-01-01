"""Free pack catalogue module — the road to a ~1 GB Core.

Purpose: discover, download and verify official Kiwix ZIM packs that
fit the Lanterna Core budget, with license and attribution declared.
Inputs: pack keys. Outputs: verified .zim files in dist/packs + registry.
Residual: torrent/mirror distribution plugs in beside HTTPS later.
"""

import hashlib, re, urllib.request
from pathlib import Path
from . import pack_manager as pm

UA = {
    "User-Agent": "Lanterna/0.6 (free open-source offline library; https://github.com/timetravel0/Lanterna)"
}
BASE = "https://lb.download.kiwix.org/zim"

CATALOG = {
    "wikipedia-it-top": {
        "title": "Wikipedia IT — voci principali (mini)",
        "category": "wikipedia",
        "prefix": "wikipedia_it_top_mini",
        "license": "CC BY-SA 4.0",
        "approx_mb": 120,
    },
    "simple-english-mini": {
        "title": "Simple English Wikipedia — introduzioni",
        "category": "wikipedia",
        "prefix": "wikipedia_en-simple_all_mini",
        "license": "CC BY-SA 4.0",
        "approx_mb": 531,
    },
    "cooking-se": {
        "title": "Cooking Stack Exchange — domande e risposte",
        "category": "stack_exchange",
        "prefix": "cooking.stackexchange.com_en_all",
        "license": "CC BY-SA (version by post date)",
        "approx_mb": 239,
    },
    "wiktionary-it": {
        "title": "Wikizionario IT — dizionario completo senza immagini",
        "category": "wiktionary",
        "prefix": "wiktionary_it_all_nopic",
        "license": "CC BY-SA 4.0",
        "approx_mb": 504,
    },
    "wiktionary-simple": {
        "title": "Simple English Wiktionary — dizionario semplice",
        "category": "wiktionary",
        "prefix": "wiktionary_en-simple_all_nopic",
        "license": "CC BY-SA 4.0",
        "approx_mb": 32,
    },
    "medicine-it": {
        "title": "Wikipedia IT Medicina — salute con immagini",
        "category": "wikipedia",
        "prefix": "wikipedia_it_medicine_maxi",
        "license": "CC BY-SA 4.0",
        "approx_mb": 274,
    },
    "medicine-en-mini": {
        "title": "Wikipedia EN Medicine — introduzioni salute",
        "category": "wikipedia",
        "prefix": "wikipedia_en_medicine_mini",
        "license": "CC BY-SA 4.0",
        "approx_mb": 175,
    },
    "diy-se-full": {
        "title": "DIY Stack Exchange completo (pack opzionale Casa)",
        "category": "stack_exchange",
        "prefix": "diy.stackexchange.com_en_all",
        "license": "CC BY-SA (version by post date)",
        "approx_mb": 2087,
    },
    "gardening-se": {
        "title": "Gardening Stack Exchange — giardino",
        "category": "stack_exchange",
        "prefix": "gardening.stackexchange.com_en_all",
        "license": "CC BY-SA (version by post date)",
        "approx_mb": 934,
    },
    "wikivoyage-it": {
        "title": "Wikivoyage IT — guide di viaggio con immagini",
        "category": "wikivoyage",
        "prefix": "wikivoyage_it_all_maxi",
        "license": "CC BY-SA 4.0",
        "approx_mb": 581,
    },
    "wikivoyage-it-nopic": {
        "title": "Wikivoyage IT — guide di viaggio senza immagini",
        "category": "wikivoyage",
        "prefix": "wikivoyage_it_all_nopic",
        "license": "CC BY-SA 4.0",
        "approx_mb": 121,
    },
    "wikipedia-it-mini": {
        "title": "Wikipedia IT — tutte le introduzioni (pack opzionale)",
        "category": "wikipedia",
        "prefix": "wikipedia_it_all_mini",
        "license": "CC BY-SA 4.0",
        "approx_mb": 3300,
    },
}

AREAS = {
    "wikipedia-it-top": ("Enciclopedia", "it"),
    "simple-english-mini": ("Enciclopedia", "en"),
    "cooking-se": ("Cucina", "en"),
    "wiktionary-it": ("Dizionario", "it"),
    "wiktionary-simple": ("Dizionario", "en"),
    "medicine-it": ("Salute", "it"),
    "medicine-en-mini": ("Salute", "en"),
    "diy-se-full": ("Casa/DIY", "en"),
    "gardening-se": ("Giardino", "en"),
    "wikipedia-it-mini": ("Enciclopedia", "it"),
    "wikivoyage-it": ("Viaggi", "it"),
    "wikivoyage-it-nopic": ("Viaggi", "it"),
}
for _k, (_a, _l) in AREAS.items():
    if _k in CATALOG:
        CATALOG[_k].update(area=_a, lang=_l)

PRESETS = {
    "leggera": {"title": "Leggera — solo Core curato e mappa", "packs": []},
    "casa": {
        "title": "Casa — enciclopedia IT, cucina, salute IT",
        "packs": ["wikipedia-it-top", "cooking-se", "medicine-it"],
    },
    "famiglia": {
        "title": "Famiglia — bilingue completa consigliata (~1,87 GB)",
        "packs": [
            "wikipedia-it-top",
            "simple-english-mini",
            "cooking-se",
            "wiktionary-it",
            "medicine-it",
            "medicine-en-mini",
            "wiktionary-simple",
        ],
    },
    "completa": {
        "title": "Completa — famiglia + giardino, viaggi, DIY intero",
        "packs": [
            "wikipedia-it-top",
            "simple-english-mini",
            "cooking-se",
            "wiktionary-it",
            "medicine-it",
            "medicine-en-mini",
            "wiktionary-simple",
            "gardening-se",
            "wikivoyage-it-nopic",
            "diy-se-full",
        ],
    },
}


def estimate_mb(keys) -> int:
    return sum(CATALOG[k]["approx_mb"] for k in keys)


def catalog_status(dist) -> list:
    installed = pm.list_packs(dist)
    rows = []
    for key, info in CATALOG.items():
        entry = installed.get(key, {})
        rows.append(
            {
                "key": key,
                **info,
                "installed": bool(entry.get("enabled")),
                "installed_mb": round(entry.get("bytes", 0) / 1e6) or None,
            }
        )
    return rows


def latest_file(category: str, prefix: str) -> str:
    req = urllib.request.Request(f"{BASE}/{category}/", headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        listing = r.read().decode("utf-8", "ignore")
    names = sorted(
        set(re.findall(rf"{re.escape(prefix)}_[0-9]{{4}}-[0-9]{{2}}\.zim", listing))
    )
    if not names:
        raise FileNotFoundError(f"Nessun file {prefix} nella lista Kiwix {category}")
    return names[-1]


def download_pack(dist: Path, key: str, progress=None) -> dict:
    info = CATALOG[key]
    filename = latest_file(info["category"], info["prefix"])
    url = f"{BASE}/{info['category']}/{filename}"
    dest_dir = dist / "packs"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / filename
    with urllib.request.urlopen(
        urllib.request.Request(url + ".sha256", headers=UA), timeout=45
    ) as r:
        digest, remote = r.read(1024).decode().split()
    if remote.lstrip("*") != filename or not re.fullmatch("[a-fA-F0-9]{64}", digest):
        raise ValueError("Kiwix checksum")
    from .updates import activate

    if dest.exists() and pm.sha256(dest) == digest:
        return activate(dist, key, dest, digest, url, info)
    import tempfile

    with tempfile.TemporaryDirectory(dir=dest_dir) as tmp:
        stage = Path(tmp) / filename
        with (
            urllib.request.urlopen(
                urllib.request.Request(url, headers=UA), timeout=120
            ) as r,
            stage.open("wb") as f,
        ):
            while chunk := r.read(1 << 20):
                f.write(chunk)
                if progress:
                    progress(f.tell())
        return activate(dist, key, stage, digest, url, info)


def core_total_bytes(dist: Path) -> int:
    total = 0
    for name in ("core.db", "places.db", "roads.db", "map.svg"):
        f = dist / name
        if f.exists():
            total += f.stat().st_size
    for entry in pm.list_packs(dist).values():
        if entry.get("enabled"):
            total += entry.get("bytes", 0)
    return total
