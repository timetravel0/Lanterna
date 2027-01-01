"""Boot a standalone copy twice, install Core offline and exercise five clients."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json, os, shutil, socket, subprocess, tempfile, time, urllib.request

binary = Path("release") / ("lanterna.exe" if os.name == "nt" else "lanterna")
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder) / "Lanterna USB"
    root.mkdir()
    exe = shutil.copy2(binary, root)
    for first in (True, False):
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            port = probe.getsockname()[1]
        base = f"http://127.0.0.1:{port}"

        def get(path):
            with urllib.request.urlopen(base + path, timeout=10) as response:
                return response.read().decode()

        proc = subprocess.Popen(
            [str(exe), "--no-browser", "--port", str(port)], cwd=root
        )
        try:
            for _ in range(120):
                if proc.poll() is not None:
                    raise RuntimeError("Exited")
                try:
                    status = json.loads(get("/health.json"))
                    break
                except OSError:
                    time.sleep(0.25)
            else:
                raise TimeoutError("Boot")
            assert status["core_ready"] == (not first)
            if first:
                assert "CATALOG_DATA" not in get("/")
                req = urllib.request.Request(
                    base + "/setup",
                    json.dumps(dict(packs=[], lang="it")).encode(),
                    {"Origin": base, "Content-Type": "application/json"},
                )
                with urllib.request.urlopen(req, timeout=10) as response:
                    assert response.status == 202
                for _ in range(100):
                    state = json.loads(get("/progress"))
                    if not state["busy"]:
                        break
                    time.sleep(0.2)
                assert state.get("ready") and not state["errors"], state
            with ThreadPoolExecutor(5) as pool:
                pages = list(pool.map(get, ["/?q=pane+senza+forno"] * 5))
            assert all(
                "Pane senza forno" in p and status["version"] in p for p in pages
            )
            assert "Lanterna" in get("/read?pack=sample&path=guida-ustione")
            assert "Pacchetti" in get("/packs")
            print(
                "PASS",
                status["version"],
                "install" if first else "restart",
                "5 clients",
            )
        finally:
            proc.terminate()
            proc.wait(timeout=30)
