"""Vault personale locale: index|search. I file restano su questo computer."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.vault import index_vault, search_vault
root = Path(__file__).parents[1]
if sys.argv[1] in ("backup","restore"):
    from getpass import getpass
    from offline_library.private_files import backup,restore
    (backup if sys.argv[1]=="backup" else restore)(Path(sys.argv[2]),Path(sys.argv[3]),getpass("Password: "))
    sys.exit()
if sys.argv[1] == "index":
    print(index_vault(Path(sys.argv[2]) if len(sys.argv) > 2 else root / "vault", root / "dist"))
else:
    for r in search_vault(root / "dist", " ".join(sys.argv[2:])):
        print("-", r["title"], "·", r["source"])
