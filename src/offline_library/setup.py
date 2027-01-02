"""Local configuration and recoverable, staged first run."""

import json, shutil, tempfile, threading
from pathlib import Path
from .content import DOCUMENTS
from .guides import GUIDES
from .pack_builder import build_all
from .pack_catalog import CATALOG, PRESETS, estimate_mb, download_pack
from .pack_manager import sha256
from .pipeline import fetch_real_selection
from .map_pack import build_map_pack
from .vault import index_vault
from . import __version__
from .catalog import REGIONS


def ready(d):
    try:
        manifest = json.loads((d / "manifest.json").read_text(encoding="utf8"))
        return any(
            p["file"] == "core.db" and p["sha256"] == sha256(d / "core.db")
            for p in manifest["packs"]
        )
    except (OSError, ValueError, KeyError, TypeError):
        return False


def install_core(d, online=False):
    d.mkdir(exist_ok=True, parents=True)
    docs = DOCUMENTS + GUIDES
    if online:
        extra = fetch_real_selection(d / "selection-cache.json")
        if not extra:
            raise ValueError("Fonti non disponibili / No sources")
        docs += extra
    with tempfile.TemporaryDirectory(dir=d) as tmp:
        stage = Path(tmp)
        build_all(stage, docs, core_name="core.db")
        if not ready(stage):
            raise ValueError("SHA-256 Core")
        for name in ("sample.zim", "core.db", "manifest.json"):
            (stage / name).replace(d / name)


class Setup:
    def __init__(self, d):
        self.d = d
        d.mkdir(parents=True, exist_ok=True)
        self.ok = ready(d)
        self.state = {"busy": False, "errors": []}
        self.lock = threading.Lock()

    def page(self):
        data = Path(__file__).with_name("wizard.html").read_text(encoding="utf8")
        return (
            data.replace("CATALOG_DATA", json.dumps([CATALOG, PRESETS, REGIONS]))
            .replace("VERSION", __version__)
            .replace("FREE_MB", str(shutil.disk_usage(self.d).free // 1000000))
        )

    def maintain(self, c):
        from .maintenance import execute

        if not self.lock.acquire(False):
            raise ValueError("Busy")
        self.state = dict(task="SHA-256", busy=True, errors=[])

        def worker():
            try:
                self.state["result"] = execute(
                    self.d,
                    c["action"],
                    c.get("key"),
                    lambda task: self.state.update(task=task),
                )
            except Exception as exc:
                self.state["errors"].append(str(exc))
            finally:
                self.state["busy"] = False
                self.lock.release()

        threading.Thread(target=worker, daemon=True).start()

    def start(self, c):
        if "action" in c:
            return self.maintain(c)
        keys = list(dict.fromkeys(c["packs"]))
        if any(k not in CATALOG for k in keys) or c["lang"] not in ("it", "en"):
            raise ValueError("Scelta non valida")
        if c.get("roads") is True:
            c["roads"] = "alpine"
        if c.get("roads") and c["roads"] not in REGIONS:
            raise ValueError("Region")
        if c.get("bbox"):
            s, w, n, e = map(float, c["bbox"])
            if not (
                -90 <= s < n <= 90
                and -180 <= w < e <= 180
                and n - s <= 1
                and e - w <= 1
            ):
                raise ValueError("Coordinate / Bounds")
            c["bbox"] = [s, w, n, e]
        if not self.lock.acquire(False):
            raise ValueError("Busy")
        self.state = {"busy": True, "errors": [], "task": "Core"}
        threading.Thread(target=self.run, args=(c, keys), daemon=True).start()

    def run(self, c, keys):
        def attempt(name, fn):
            self.state["task"] = name
            try:
                fn()
            except Exception as ex:
                self.state["errors"].append(name + " · " + str(ex)[:160])

        d = self.d
        try:
            if not self.ok:
                attempt("Core", lambda: install_core(d))
                self.ok = ready(d)
            if not self.ok:
                return
            prefs = d / "settings.json"
            tmp = d / "settings.tmp"
            tmp.write_text(json.dumps(c))
            tmp.replace(prefs)
            if c.get("vault"):
                attempt("Vault", lambda: index_vault(d / "vault", d))
            if c.get("online"):
                attempt("Wikipedia / Stack Exchange", lambda: install_core(d, True))
                if (d / "semantic" / "enabled").exists():
                    from .semantic import build

                    attempt(
                        "MiniLM",
                        lambda: build(d, lambda task: self.state.update(task=task)),
                    )
            if c.get("roads"):
                from .roads import region

                selected = REGIONS[c["roads"]]
                attempt(
                    "OSM · SHA-256",
                    lambda: region(d, selected["url"], selected["sha256"]),
                )
            if c.get("bbox"):
                attempt("OSM", lambda: build_map_pack(d, "Area", c["bbox"]))
            for key in keys:

                def progress(size):
                    self.state["task"] = f"{key} · {size / 1000000:.1f} MB · SHA-256"

                attempt(key, lambda: download_pack(d, key, progress))
        except Exception as ex:
            self.state["errors"].append(str(ex)[:160])
        finally:
            self.state.update(busy=False, ready=self.ok)
            self.lock.release()
