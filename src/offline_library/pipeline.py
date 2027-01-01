"""Open content pipeline module.

Purpose: fetch the curated real selection from official APIs with
attribution, so anyone can rebuild the Core pack from source.
Inputs: curated title lists below. Outputs: Document records with
source URL and license per item. Residual: full-text dumps and media
filtering come with the GB-scale pack builder; extracts are capped.
"""
import html, json, re, time, urllib.error, urllib.parse, urllib.request
from dataclasses import asdict
from pathlib import Path
from .content import Document

UA = {"User-Agent": "Lanterna/0.3 (free open-source offline library; https://github.com/timetravel0/Lanterna)"}

IT_TITLES = ["Fotosintesi","Sistema solare","Acqua","Elettricità","Primo soccorso",
 "Febbre","Influenza","Vaccino","Terremoto","Alluvione","Incendio","Riciclaggio",
 "Compostaggio","Orto","Ape","Luna","Sole","Terra","Italia","Roma",
 "Leonardo da Vinci","Dante Alighieri","Matematica","Geometria","Gravità",
 "Evoluzione","Cellula","Batterio","Virus","Cuore","Cervello","Alimentazione",
 "Vitamina","Proteine","Carboidrati","Lievito","Fermentazione","Batteria elettrica",
 "Magnete","Bussola","Clima","Stagione","Pioggia","Neve","Frazione (matematica)"]
EN_TITLES = ["Photosynthesis","Solar System","Water","Electricity","First aid",
 "Fever","Earthquake","Flood","Fire","Recycling","Garden","Bee","Moon","Sun",
 "Earth","Gravity","Evolution","Cell (biology)","Heart","Brain","Food",
 "Vitamin","Yeast","Magnet","Compass","Climate","Rain","Snow","Mathematics"]

def _get_json(url: str) -> dict:
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8"))
            if data.get("backoff"):
                time.sleep(min(int(data["backoff"]), 10))
            return data
        except urllib.error.HTTPError as e:
            last = e
            time.sleep(2 * (attempt + 1))
    raise last

def fetch_wikipedia(lang: str, titles: list[str]) -> list[Document]:
    host = "it.wikipedia.org" if lang == "it" else "simple.wikipedia.org"
    docs = []
    for i in range(0, len(titles), 20):
        batch = titles[i:i+20]
        params = {"action": "query", "prop": "extracts", "explaintext": "1",
                  "exintro": "1", "exchars": "1200", "exlimit": "max",
                  "titles": "|".join(batch), "format": "json",
                  "formatversion": "2", "redirects": "1"}
        url = f"https://{host}/w/api.php?" + urllib.parse.urlencode(params)
        data = _get_json(url)
        for page in data.get("query", {}).get("pages", []):
            extract = (page.get("extract") or "").strip()
            if len(extract) < 120:
                continue
            title = page["title"]
            docs.append(Document(
                id=f"wiki-{lang}-{re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')}",
                title=title, lang=lang,
                area="Enciclopedia" if lang == "it" else "Encyclopedia",
                kind="enciclopedia" if lang == "it" else "encyclopedia",
                body=extract,
                source=f"Wikipedia ({host}): https://{host}/wiki/{urllib.parse.quote(title.replace(' ','_'))}",
                license="CC BY-SA 4.0"))
    return docs

def _strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()

def fetch_se(site: str, area: str, limit: int = 30, tagged: str | None = None) -> list[Document]:
    """Top voted Stack Exchange Q&A with accepted answers, attribution kept."""
    params = {"order": "desc", "sort": "votes", "site": site,
              "pagesize": str(limit), "filter": "withbody"}
    if tagged:
        params["tagged"] = tagged
    data = _get_json("https://api.stackexchange.com/2.3/questions?" + urllib.parse.urlencode(params))
    questions = [q for q in data.get("items", []) if q.get("accepted_answer_id")]
    if not questions:
        return []
    ids = ";".join(str(q["accepted_answer_id"]) for q in questions)
    aparams = {"order": "desc", "sort": "votes", "site": site, "filter": "withbody"}
    adata = _get_json(f"https://api.stackexchange.com/2.3/answers/{ids}?" + urllib.parse.urlencode(aparams))
    answers = {a["answer_id"]: a for a in adata.get("items", [])}
    docs = []
    for q in questions:
        a = answers.get(q["accepted_answer_id"])
        if not a:
            continue
        body = _strip_html(q.get("body", ""))[:900] + "\n\nRisposta accettata / Accepted answer: " + _strip_html(a.get("body", ""))[:2600]
        owner = a.get("owner", {})
        docs.append(Document(
            id=f"{site}-se-{q['question_id']}",
            title=html.unescape(q["title"]), lang="en", area=area,
            kind="guide", body=body,
            source=(f"{site} Stack Exchange: {q['link']} · answer by "
                    f"{owner.get('display_name','unknown')} ({owner.get('link','')})"),
            license="CC BY-SA (version by post date)"))
    return docs

def fetch_cooking_se(limit: int = 30) -> list[Document]:
    return fetch_se("cooking", "Cucina/Cooking", limit)

DIY_TAGS = ["plumbing", "electrical", "heating", "insulation", "painting",
            "doors", "windows", "flooring", "roof", "water-heater"]

def fetch_diy_curated(per_tag: int = 15) -> list[Document]:
    """Curated DIY subset: top accepted Q&A per home topic, not the 1.9 GB pack."""
    docs, seen = [], set()
    for tag in DIY_TAGS:
        for d in fetch_se("diy", "Casa/DIY", per_tag, tagged=tag):
            if d.id not in seen:
                seen.add(d.id); docs.append(d)
    return docs

def fetch_real_selection(cache: Path | None = None) -> list[Document]:
    """Fetch live, cache to disk, fall back to cache when an API is down."""
    docs, errors = [], []
    for fetch in (lambda: fetch_wikipedia("it", IT_TITLES),
                  lambda: fetch_wikipedia("en", EN_TITLES),
                  lambda: fetch_cooking_se(30), fetch_diy_curated):
        try:
            docs += fetch()
        except Exception as e:  # keep building with what arrived
            errors.append(str(e))
    if cache is not None and (docs or cache.exists()):
        cache.parent.mkdir(parents=True, exist_ok=True)
        cached = []
        if cache.exists():
            cached = json.loads(cache.read_text(encoding="utf8"))
        by_id = {d["id"]: d for d in cached}
        by_id.update({d.id: asdict(d) for d in docs})
        cache.write_text(json.dumps(list(by_id.values()), ensure_ascii=False, indent=1), encoding="utf8")
        docs = [Document(**d) for d in by_id.values()]
    if errors:
        print("Avvisi pipeline (uso cache se presente):", errors)
    return docs
