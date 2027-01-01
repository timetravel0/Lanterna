"""Local extraction and authenticated, password-protected vault archive."""

import io, os, subprocess, zipfile

IMAGES = {".png", ".jpg", ".jpeg", ".tif", ".tiff"}


def extract(f):
    if f.suffix.lower() == ".pdf":
        from pypdf import PdfReader

        return "\n".join(p.extract_text() or "" for p in PdfReader(f).pages)
    if f.suffix.lower() in IMAGES:
        return subprocess.run(
            [
                "tesseract",
                str(f.resolve()),
                "stdout",
                "-l",
                os.getenv("LANTERNA_OCR", "eng"),
            ],
            timeout=90,
            check=True,
            capture_output=True,
        ).stdout.decode("utf8")
    return f.read_text(encoding="utf8", errors="ignore")


def cipher(password, salt):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    if len(password) < 12:
        raise ValueError("Minimo 12 caratteri")
    return AESGCM(
        Scrypt(salt=salt, length=32, n=2**16, r=8, p=1).derive(password.encode())
    )


def backup(folder, dest, password):
    if not folder.is_dir() or folder.resolve() in dest.resolve().parents:
        raise ValueError("Usare una cartella esistente e destinazione esterna")
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as z:
        for f in folder.rglob("*"):
            if (
                f.is_file()
                and not f.is_symlink()
                and folder.resolve() in f.resolve().parents
            ):
                z.write(f, f.relative_to(folder))
    salt, nonce = os.urandom(16), os.urandom(12)
    blob = cipher(password, salt).encrypt(nonce, data.getvalue(), b"LV1")
    with dest.open("xb") as output:
        output.write(b"LV1" + salt + nonce + blob)


def restore(src, folder, password):
    blob = src.read_bytes()
    if blob[:3] != b"LV1":
        raise ValueError("Formato")
    clear = cipher(password, blob[3:19]).decrypt(blob[19:31], blob[31:], b"LV1")
    with zipfile.ZipFile(io.BytesIO(clear)) as z:
        folder.mkdir(mode=0o700)
        z.extractall(folder)
