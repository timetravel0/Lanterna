import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.pack_builder import build_all
print(json.dumps(build_all(Path(__file__).parents[1] / "dist"), indent=2, ensure_ascii=False))
