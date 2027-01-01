"""Gate: 50 real home/family questions IT/EN, right answer in top 3."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from offline_library.search import search_all

DIST = Path(__file__).parents[1] / "dist"
CASES = [
 ("come trattare una scottatura","guida-ustione"),("how to treat a burn","guide-burn"),
 ("tubo che perde sotto il lavello","guida-tubo"),("leaking pipe under sink","guide-leaking-pipe"),
 ("pane senza forno","guida-pane"),("bread without oven","guide-bread"),
 ("quanta acqua tenere in casa","guida-acqua"),("fotosintesi bambini","guida-fotosintesi"),
 ("photosynthesis simple","guide-photosynthesis"),("foratura bici camera aria","guida-bici"),
 ("mappa bussola orientarsi","guida-mappa"),("febbre bambino cosa fare","guida-febbre-bambino"),
 ("fever child what to do","guide-child-fever"),("taglio sanguina premere garza","guida-taglio"),
 ("soffoca cibo colpi scapole","guida-soffocamento"),("manca corrente casa quadro","guida-corrente-manca"),
 ("power cut home breaker","guide-power-out"),("caldaia blocco pressione reset","guida-riscaldamento"),
 ("muffa bagno umidita","guida-muffa"),("scarico intasato ventosa sifone","guida-scarico"),
 ("uova fresche galleggia acqua","guida-uova"),("riso cotto frigo conservare","guida-riso"),
 ("cooked rice refrigerate safely","guide-rice"),("congelare porzioni etichetta","guida-congelare"),
 ("orto balcone semina sole","guida-orto-semina"),("piante vacanza acqua bottiglie","guida-piante-acqua"),
 ("catena bici olio rumore","guida-bici-catena"),("auto batteria scarica cavi","guida-auto-batteria"),
 ("documenti casa cartella garanzie","guida-documenti-casa"),("kit blackout torce acqua radio","guida-blackout-kit"),
 ("blackout kit torches water radio","guide-blackout-kit"),("bambini sole crema scottature","guida-bambini-sole"),
 ("puntura vespa pungiglione allergia","guida-insetti"),("raccolta differenziata contenitori","guida-riciclo"),
 ("compost odori strati secchi","guida-compost"),("sistema solare pianeti","wiki-it-sistema-solare"),
 ("terremoto cosa succede","wiki-it-terremoto"),("vaccino come funziona","wiki-it-vaccino"),
 ("gravita terra attrazione","wiki-it-interazione-gravitazionale"),("cellula biologia nucleo","wiki-it-cellula"),
 ("leonardo da vinci pittore","wiki-it-leonardo-da-vinci"),("dante alighieri divina commedia","wiki-it-dante-alighieri"),
 ("solar system planets","wiki-en-solar-system"),("earthquake ground shaking","wiki-en-earthquake"),
 ("gravity earth attraction","wiki-en-gravity"),("cell biology nucleus","wiki-en-cell"),
 ("first aid help injured","wiki-en-first-aid"),("primo soccorso ferito aiuto","wiki-it-primo-soccorso"),
 ("api impollinazione miele","wiki-it-apis"),("luna fasi satellite terra","wiki-it-luna"),
]
ok, start = 0, time.perf_counter()
for query, expected in CASES:
    top = [r["id"] for r in search_all(DIST, query, 3)]
    passed = any(expected in t for t in top)
    ok += passed
    print(f"{'PASS' if passed else 'FAIL'}  {query!r} -> {top} (atteso {expected})")
elapsed = time.perf_counter() - start
print(f"\nGate 50 domande: {ok}/{len(CASES)} nei primi 3, media {elapsed/len(CASES)*1000:.0f} ms/query")
sys.exit(0 if ok >= 45 else 1)
