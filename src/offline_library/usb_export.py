"""Guided USB export module — Lanterna that travels on a stick.

Purpose: copy app + Core + enabled packs to a USB folder with start
scripts for Windows/macOS/Linux and a checksum manifest, then verify.
Vault is excluded unless explicitly requested (private home documents).
Inputs: repo root, dist, destination. Outputs: manifest dict.
Residual: exFAT formatting guidance lives in docs; we never format.
"""

import hashlib, json, shutil
from pathlib import Path
from . import __version__
from .pack_manager import list_packs, sha256

START_WINDOWS = """@echo off
cd /d %~dp0
if exist lanterna.exe (lanterna.exe --lan) else (py lanterna.py --lan)
pause
"""
START_POSIX = """#!/bin/sh
cd "$(dirname "$0")"
case "$(uname)" in
Darwin) app=./lanterna-macos ;;
Linux) app=./lanterna-linux ;;
esac
if [ -x "$app" ]; then "$app" --lan; elif [ -x ./lanterna ]; then ./lanterna --lan; else python3 lanterna.py --lan; fi
"""
README_USB = """# Lanterna su USB — gratis e open source

1. Inserisci la chiavetta nel computer di casa.
2. Windows: doppio clic su AVVIA-Lanterna.bat · Mac/Linux: ./avvia-lanterna.sh
3. Si apre Lanterna nel browser. Per telefono/tablet usa l'indirizzo e il
   codice di abbinamento mostrati dal computer, stesso Wi-Fi di casa.
4. Funziona senza internet. Non serve account.

Verifica integrità: python3 tools/verify_usb.py .
Licenze e fonti: manifest.json e registry dei pack. HiddenBytes:
https://worlds.hiddenbytes.dev
"""


def _copy(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def export_usb(repo: Path, dist: Path, dest: Path, include_vault: bool = False) -> dict:
    target = dest / "Lanterna"
    if target.exists() and any(target.iterdir()):
        raise FileExistsError("Usare una destinazione vuota per evitare dati residui")
    target.mkdir(parents=True, exist_ok=True)
    for binary in ("lanterna", "lanterna.exe", "lanterna-linux", "lanterna-macos"):
        if (repo / "release" / binary).is_file():
            _copy(repo / "release" / binary, target / binary)
    if (repo / "requirements.txt").exists():
        _copy(repo / "requirements.txt", target / "requirements.txt")
    for name in ("lanterna.py", "README.md", "LICENSE"):
        _copy(repo / name, target / name)
    for folder in ("src", "tools", "docs"):
        shutil.copytree(
            repo / folder,
            target / folder,
            ignore=shutil.ignore_patterns("__pycache__"),
            dirs_exist_ok=True,
        )
    out_dist = target / "dist"
    out_dist.mkdir(exist_ok=True)
    for name in (
        "core.db",
        "manifest.json",
        "places.db",
        "roads.db",
        "map.svg",
        "map-manifest.json",
        "registry.json",
    ):
        if (dist / name).exists():
            _copy(dist / name, out_dist / name)
    from .navigation import graph, verify

    entry = graph(dist)
    if entry:
        folder, meta = entry
        verify(folder, meta)
        for name in meta["tiles"]:
            _copy(folder / name, out_dist / folder.name / name)
    if (dist / "semantic" / "enabled").exists():
        from .semantic import FILES, verify

        folder = dist / "semantic"
        verify(folder)
        meta = json.loads((folder / "manifest.json").read_text())
        if meta["index"] != sha256(folder / "index.npz") or meta["core"] != sha256(
            dist / "core.db"
        ):
            raise ValueError("Ricostruire indice MiniLM prima di esportare")
        for name in (*FILES, "manifest.json", "enabled", "index.npz"):
            _copy(folder / name, out_dist / "semantic" / name)
    if (dist / "settings.json").exists():
        prefs = json.loads((dist / "settings.json").read_text())
        (out_dist / "settings.json").write_text(
            json.dumps(
                dict(
                    games=prefs.get("games", []),
                    lang=prefs.get("lang", "it"),
                    vault=include_vault,
                )
            )
        )
    if (dist / "registry.json").exists():
        packs = {
            k: {a: b for a, b in v.items() if a != "previous"}
            for k, v in list_packs(dist).items()
            if v.get("enabled")
        }
        (out_dist / "registry.json").write_text(json.dumps(dict(packs=packs)))
    enabled = {e["file"] for e in list_packs(dist).values() if e.get("enabled")}
    for zim in sorted((dist / "packs").glob("*.zim")):
        if zim.name in enabled:
            _copy(zim, out_dist / "packs" / zim.name)
    if include_vault and (dist / "vault.db").exists():
        _copy(dist / "vault.db", out_dist / "vault.db")
    (target / "AVVIA-Lanterna.bat").write_text(START_WINDOWS)
    start = target / "avvia-lanterna.sh"
    start.write_text(START_POSIX, encoding="utf8", newline="\n")
    start.chmod(0o755)
    (target / "LEGGIMI-USB.md").write_text(README_USB, encoding="utf8")
    files = []
    for f in sorted(target.rglob("*")):
        if f.is_file() and f.name != "usb-manifest.json":
            files.append(
                {
                    "path": f.relative_to(target).as_posix(),
                    "bytes": f.stat().st_size,
                    "sha256": sha256(f),
                }
            )
    manifest = {
        "name": "lanterna-usb",
        "version": __version__,
        "include_vault": include_vault,
        "total_bytes": sum(f["bytes"] for f in files),
        "files": files,
    }
    (target / "usb-manifest.json").write_text(json.dumps(manifest, indent=2))
    return manifest


def verify_usb(target: Path) -> dict:
    manifest = json.loads((target / "usb-manifest.json").read_text())
    bad = []
    for entry in manifest["files"]:
        f = target / entry["path"]
        if (
            not f.exists()
            or f.stat().st_size != entry["bytes"]
            or sha256(f) != entry["sha256"]
        ):
            bad.append(entry["path"])
    return {
        "version": manifest["version"],
        "files": len(manifest["files"]),
        "total_bytes": manifest["total_bytes"],
        "corrupt": bad,
        "ok": not bad,
    }
