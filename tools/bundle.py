"""Build from a clean environment, never embed application data."""

import PyInstaller.__main__
from pathlib import Path
import os
import ssl

# Some Python distributions load an extra certificate distrust list beside ssl.py.
# Preserve their TLS policy in frozen applications.
distrust = Path(ssl.__file__).with_name("codex-rejected-cas.pem")
tls_data = (
    ["--add-data", str(distrust) + os.pathsep + "."] if distrust.is_file() else []
)

routing = []
try:
    import valhalla
except ImportError:
    valhalla = None
if valhalla:
    binary = (
        valhalla.PYVALHALLA_DIR
        / "bin"
        / ("valhalla_build_tiles.exe" if os.name == "nt" else "valhalla_build_tiles")
    )
    routing = [
        "--add-binary",
        str(binary) + os.pathsep + "valhalla/bin",
        "--copy-metadata",
        "pyvalhalla",
    ]
    if os.name == "nt":
        routing += [
            "--add-binary",
            str(valhalla.PYVALHALLA_DIR.parent / "pyvalhalla.libs" / "*.dll")
            + os.pathsep
            + "pyvalhalla.libs",
        ]
os.chdir(Path(__file__).resolve().parents[1])
PyInstaller.__main__.run(
    [
        "--onefile",
        *tls_data,
        *routing,
        "--collect-binaries",
        "onnxruntime",
        "--copy-metadata",
        "tokenizers",
        "--noconfirm",
        "--name",
        "lanterna",
        "--paths",
        "src",
        "--hidden-import",
        "libzim",
        "--hidden-import",
        "uuid",
        "--add-data",
        str(Path("src/offline_library/*.html").resolve())
        + os.pathsep
        + "offline_library",
        "--add-data",
        str(Path("src/offline_library/catalog.json").resolve())
        + os.pathsep
        + "offline_library",
        "--distpath",
        "release",
        "--workpath",
        "release/work",
        "--specpath",
        "release",
        str(Path("lanterna.py").resolve()),
    ]
)
