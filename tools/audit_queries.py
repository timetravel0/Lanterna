"""Regression cases from the RC2 audit. Not an independent validation set."""

import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))
from offline_library.search import search_all

CASES = [
    ("Ho una perdita sotto il lavandino", "guida-tubo"),
    ("Water is dripping in my kitchen cupboard", "guide-leaking-pipe"),
    ("Non ho il forno, come posso fare il pane?", "guida-pane"),
    ("Can I bake a loaf in a frying pan?", "guide-bread"),
    ("Quanti litri devo mettere da parte per la famiglia?", "guida-acqua"),
    ("Come fanno le piante a trasformare la luce in energia?", "guida-fotosintesi"),
    ("How do plants turn sunlight into food?", "guide-photosynthesis"),
    ("La ruota della bicicletta si è sgonfiata", "guida-bici"),
    ("Sono al buio, cosa devo controllare?", "guida-corrente-manca"),
    ("What should I keep at home for a power outage?", "guide-blackout-kit"),
]
if __name__ == "__main__":
    passed = 0
    for q, target in CASES:
        results = search_all(root / "dist", q, 3)
        ok = target in [r["id"] for r in results]
        passed += ok
        print(ok, target, [r["id"] for r in results])
    print(passed, len(CASES))
    sys.exit(passed != len(CASES))
