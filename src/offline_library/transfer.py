"""Restartable HTTPS downloads with final digest validation."""

import re, shutil, urllib.request, urllib.error
from .pack_manager import sha256


def fetch(url, path, digest, headers=None, progress=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    offset = path.stat().st_size if path.exists() else 0
    if offset and sha256(path) == digest:
        return path
    req = urllib.request.Request(url, headers=headers or {})
    if offset:
        req.add_header("Range", f"bytes={offset}-")
    try:
        response = urllib.request.urlopen(req, timeout=120)
    except urllib.error.HTTPError as exc:
        if offset and exc.code == 416:
            path.unlink()
            return fetch(url, path, digest, headers, progress)
        raise
    with response as r:
        if r.status == 206:
            match = re.fullmatch(
                r"bytes (\d+)-(\d+)/(\d+)", r.headers.get("Content-Range", "")
            )
            if not match or int(match[1]) != offset or int(match[2]) >= int(match[3]):
                raise ValueError("Content-Range")
            total = int(match[3])
        elif r.status == 200:
            offset = 0
            total = int(r.headers.get("Content-Length", 0))
        else:
            raise ValueError("HTTP " + str(r.status))
        with path.open("ab" if offset else "wb") as out:
            if total - offset > shutil.disk_usage(path.parent).free:
                raise OSError("Spazio insufficiente")
            while chunk := r.read(1024 * 1024):
                out.write(chunk)
                if progress:
                    progress(out.tell())
    if total and path.stat().st_size < total:
        raise IOError("Download interrotto · riprova per riprendere")
    if sha256(path) != digest:
        path.unlink()
        raise ValueError("SHA-256 mismatch")
    return path
