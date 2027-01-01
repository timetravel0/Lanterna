"""Zip only the verified executable, tracked source and documentation."""

import hashlib, os, platform, subprocess, sys, zipfile
from pathlib import Path

sys.path.insert(0, str(Path("src").resolve()))
from offline_library import __version__

binary = Path("release") / ("lanterna.exe" if os.name == "nt" else "lanterna")
name = f"Lanterna-{platform.system()}-{platform.machine()}-{__version__}"
archive = binary.with_name(name + ".zip")
with zipfile.ZipFile(archive, "w") as z:
    z.write(binary, "Lanterna/" + binary.name)
    for path in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"):
        if path:
            if path.startswith(("dist/", "vault/", "release/")) or path.endswith(
                (".zim", ".db")
            ):
                raise ValueError(path)
            z.write(path, "Lanterna/source/" + path)
    z.write("docs/installazione.md", "Lanterna/Installazione.md")
    if z.testzip():
        raise ValueError("CRC")
with archive.open("rb") as stream:
    digest = hashlib.file_digest(stream, "sha256").hexdigest()
archive.with_suffix(".zip.sha256").write_text(digest + "  " + archive.name + "\n")
print(archive, digest)
