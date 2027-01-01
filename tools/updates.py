import json, sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))
from offline_library.updates import check, rollback
from offline_library.pack_catalog import download_pack
from offline_library.pack_manager import _registry

d = root / "dist"
action = sys.argv[1] if len(sys.argv) > 1 else "check"
if action == "history":
    result = _registry(d).get("changes", [])
elif action == "check":
    result = check(d)
else:
    result = {"install": download_pack, "rollback": rollback}[action](d, sys.argv[2])
print(json.dumps(result, indent=2))
