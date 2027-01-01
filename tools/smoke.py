import os, subprocess, tempfile, time, urllib.request

with tempfile.TemporaryDirectory() as d:
    p = subprocess.Popen(
        [
            "release/lanterna" + (".exe" if os.name == "nt" else ""),
            "--data",
            d,
            "--no-browser",
        ]
    )
    try:
        for _ in range(100):
            if p.poll() is not None:
                raise RuntimeError("Exited")
            try:
                assert (
                    b"worlds.hiddenbytes.dev"
                    in urllib.request.urlopen(
                        "http://127.0.0.1:8765/", timeout=2
                    ).read()
                )
                break
            except OSError:
                time.sleep(0.25)
        else:
            raise TimeoutError()
    finally:
        p.terminate()
        p.wait()
