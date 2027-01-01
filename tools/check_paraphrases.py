"""Small holdout written after RC3 ranking was frozen."""

from audit_queries import root, search_all

cases = [
    (
        "I miei pomodori sul terrazzo restano senza irrigazione per una settimana",
        "guida-piante-acqua",
    ),
    ("Il lavandino scarica molto lentamente", "guida-scarico"),
    ("La catena della bicicletta cigola", "guida-bici-catena"),
    (
        "Come tengo in ordine le garanzie degli elettrodomestici?",
        "guida-documenti-casa",
    ),
    ("Ci sono macchie nere sulle pareti umide del bagno", "guida-muffa"),
    ("Come capisco se un uovo è ancora buono?", "guida-uova"),
    ("The lights went out in every room", "guide-power-out"),
    ("How should I refrigerate leftover rice?", "guide-rice"),
    ("Why do leaves need sunshine?", "guide-photosynthesis"),
    ("My sink pipe has a slow leak", "guide-leaking-pipe"),
]
if __name__ == "__main__":
    passed = 0
    for q, target in cases:
        ids = [r["id"] for r in search_all(root / "dist", q, 3)]
        passed += target in ids
        print(target in ids, target, ids[0] if ids else "-")
    print(passed, len(cases))
