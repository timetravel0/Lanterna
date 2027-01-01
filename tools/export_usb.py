"""Guided USB copy: export_usb.py /path/to/USB [--include-vault]
Vault excluded by default: private home documents stay home unless asked."""
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.pack_catalog import core_total_bytes
from offline_library.usb_export import export_usb, verify_usb
repo = Path(__file__).parents[1]; dist = repo / "dist"
dest = Path(sys.argv[1]); dest.mkdir(parents=True, exist_ok=True); include_vault = "--include-vault" in sys.argv
need = core_total_bytes(dist)
free = shutil.disk_usage(dest).free
print(f"Serve ~{need/1e9:.2f} GB, liberi {free/1e9:.2f} GB su {dest}")
if free < need:
    sys.exit("Spazio insufficiente sulla destinazione.")
if include_vault:
    print("ATTENZIONE: includo il vault personale sulla USB.")
manifest = export_usb(repo, dist, dest, include_vault)
check = verify_usb(dest / "Lanterna")
print(json.dumps({"exported_gb": round(manifest["total_bytes"]/1e9, 2),
                  "files": len(manifest["files"]), "verify": check}, indent=2))
