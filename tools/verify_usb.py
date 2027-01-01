"""Verify a Lanterna USB folder against its checksum manifest."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.usb_export import verify_usb
print(json.dumps(verify_usb(Path(sys.argv[1] if len(sys.argv) > 1 else ".")), indent=2))
