"""Build from a clean environment, never embed application data."""

import PyInstaller.__main__
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parents[1])
PyInstaller.__main__.run(
    [
        "--onefile",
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
