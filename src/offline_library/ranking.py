"""Source-neutral lexical ranking plus transparent bilingual concept expansion."""

import re, unicodedata
from collections import Counter

STOP = set(
    "a ad the la an il lo gli le un una di del della delle da per in nel at and e is i to of do ho can my sotto in under my can into turn part parte how how quale come cosa devo quanta quanti what should sotto with mi si ha che non sono al con posso fare".split()
)
GROUPS = [
    "leak leaking dripping drips perdita perde gocciola tubo pipe",
    "lavello lavandino sink",
    "bread loaf pane",
    "oven forno",
    "skillet padella frying pan",
    "litri acqua water litres liters",
    "tenere conservare scorta riserva mettere",
    "power corrente elettricita buio blackout outage",
    "foratura gomma sgonfia sgonfiata puncture",
    "bicycle bike bici bicicletta",
    "photosynthesis fotosintesi sunlight luce piante plants",
    "scottatura ustione burn burns",
    "bambino bambini child children",
    "febbre fever",
    "farmacia farmacie pharmacy pharmacies",
    "ospedale ospedali hospital",
    "scuola school",
    "panetteria bakery",
    "supermercato supermarket",
    "biblioteca library",
    "polizia police",
]
ALIASES = {w: set(g.split()) for g in GROUPS for w in g.split()}
PLACES = set("pharmacy hospital school bakery supermarket library police".split())


def words(s):
    return re.findall(
        r"[^\W_]+",
        "".join(
            c
            for c in unicodedata.normalize("NFKD", s.casefold())
            if not unicodedata.combining(c)
        ),
    )


def tokens(q):
    raw = words(q)[:24]
    return list(dict.fromkeys([w for w in raw if w not in STOP] or raw))


def expanded(q):
    return list(
        dict.fromkeys(t for w in tokens(q) for t in [w, *sorted(ALIASES.get(w, ()))])
    )


def rank(rows, q, limit):
    original = set(tokens(q))
    if not original:
        return []
    related = set(expanded(q)) - original
    places = (original | related) & PLACES
    hints = set(words(q))
    language = (
        "en"
        if hints.intersection("the is water do my can how what with at for to".split())
        else "it"
        if hints.intersection("il le la mia come devo sono da di sotto posso".split())
        else None
    )
    counts = Counter()
    scored = []
    for r in rows:
        source = r.get("pack", r["origin"])
        pos = counts[source]
        counts[source] += 1
        title = set(words(r["title"]))
        body = set(words(r.get("body", "")[:1200]))
        score = 3 / (pos + 1) + 4 * len(title & original) + 0.6 * len(body & original)
        score += 2.7 * len(title & related) + 0.35 * len(body & related)
        if words(r["title"]) == words(q):
            score += 14
        if r["origin"] == "mappa" and places & body:
            score += 24
        if (
            r.get("kind") in ("guida", "guide")
            and len(words(q)) >= 4
            and (title & (original | related))
        ):
            score += (
                5.5
                if hints.intersection({"can", "come", "how", "posso", "devo"})
                else 4
            )
        if r.get("area") in ("Kids/School", "Bambini/Scuola", "Scuola") and title & (
            original | related
        ):
            score += 6
        if title & related and len(body & original) > 1:
            score += 2
        if language and r.get("lang") == language:
            score += 3.5
        concepts = {frozenset(ALIASES.get(w, {w})) for w in original}
        score += 3 * sum(bool(group & (body | title)) for group in concepts)
        if (
            len(original) > 1
            and title & (original | related)
            and r["id"].startswith(("guida-", "guide-"))
        ):
            score += 3
        scored.append((score, r))
    return [r for _, r in sorted(scored, key=lambda pair: -pair[0])[:limit]]
