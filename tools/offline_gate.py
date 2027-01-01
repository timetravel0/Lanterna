"""Exercise the existing 50-question gate with Python network access denied."""

import runpy, sys
from pathlib import Path


def deny(event, args):
    if event in ("socket.connect", "socket.getaddrinfo", "socket.sendto"):
        raise RuntimeError("Offline test: " + event)


sys.addaudithook(deny)
runpy.run_path(str(Path(__file__).with_name("run_gate.py")), run_name="__main__")
