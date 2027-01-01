"""Pack manager: list|install <file> <manifest.json> <nome>|disable|enable|remove <nome>"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library import pack_manager as pm
dist = Path(__file__).parents[1] / "dist"
cmd = sys.argv[1]
if cmd == "list": print(json.dumps(pm.list_packs(dist), indent=2, ensure_ascii=False))
elif cmd == "install": print(pm.install_pack(dist, Path(sys.argv[2]), json.loads(Path(sys.argv[3]).read_text()), sys.argv[4]))
elif cmd == "disable": print(pm.set_enabled(dist, sys.argv[2], False))
elif cmd == "enable": print(pm.set_enabled(dist, sys.argv[2], True))
elif cmd == "remove": pm.remove_pack(dist, sys.argv[2]); print("rimosso", sys.argv[2])
