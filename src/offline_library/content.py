"""Sample curated content module.

Purpose: prove bilingual home/family search with original sample guides.
Inputs: none. Outputs: Document records with source/license/date metadata.
Residual: sample only; real packs come from the open selection pipeline.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Document:
    id: str
    title: str
    lang: str
    area: str
    kind: str
    body: str
    source: str
    license: str
    date: str = "2027-01-01"

DOCUMENTS = [
    Document("guida-ustione", "Come trattare una scottatura lieve", "it", "Salute", "guida",
             "Raffredda la zona sotto acqua corrente fresca per 20 minuti. Togli anelli e indumenti stretti prima che gonfi. Copri con garza sterile senza stringere. Non usare ghiaccio, burro o dentifricio. Chiama i soccorsi se la scottatura e grande, sul viso o su un bambino piccolo. Informazione generale, non consulenza medica.",
             "Guida originale HiddenBytes (campione spike)", "CC BY-SA 4.0"),
    Document("guide-burn", "How to treat a minor burn", "en", "Health", "guide",
             "Cool the area under cool running water for 20 minutes. Remove rings and tight clothing before swelling. Cover loosely with sterile gauze. Do not use ice, butter or toothpaste. Call emergency services if the burn is large, on the face, or on a small child. General information, not medical advice.",
             "Original HiddenBytes guide (spike sample)", "CC BY-SA 4.0"),
    Document("guida-tubo", "Tubo che perde sotto il lavello", "it", "Casa", "guida",
             "Chiudi la valvola dell acqua, metti un secchio sotto il sifone, asciuga i tubi e individua il punto esatto della perdita. Stringi a mano le ghiere, sostituisci la guarnizione se rovinata, riapri lentamente e controlla. Se perde dal muro o dalla valvola, chiama un idraulico.",
             "Guida originale HiddenBytes (campione spike)", "CC BY-SA 4.0"),
    Document("guide-leaking-pipe", "Leaking pipe under the sink", "en", "Home", "guide",
             "Turn off the water valve, put a bucket under the trap, dry the pipes and find the exact leak. Hand-tighten the nuts, replace a damaged washer, reopen slowly and check. If the leak is in the wall or valve, call a plumber.",
             "Original HiddenBytes guide (spike sample)", "CC BY-SA 4.0"),
    Document("guida-pane", "Pane senza forno in padella", "it", "Cucina", "guida",
             "Mescola farina, acqua, lievito e sale, lascia lievitare, forma dischi sottili e cuoci in padella calda con coperchio circa 2 minuti per lato. Utile quando il forno non funziona o manca corrente.",
             "Guida originale HiddenBytes (campione spike)", "CC BY-SA 4.0"),
    Document("guide-bread", "Bread without an oven", "en", "Cooking", "guide",
             "Mix flour, water, yeast and salt, let it rise, shape thin rounds and cook in a hot covered pan about 2 minutes per side. Useful when the oven is broken or power is out.",
             "Original HiddenBytes guide (spike sample)", "CC BY-SA 4.0"),
    Document("guida-acqua", "Quanta acqua tenere in casa", "it", "Casa", "guida",
             "Tieni acqua potabile per almeno tre giorni per ogni persona, ruota le scorte ogni sei mesi, conserva in contenitori puliti al buio e segna la data. Per animali e neonati aggiungi una riserva extra.",
             "Guida originale HiddenBytes (campione spike)", "CC BY-SA 4.0"),
    Document("guida-fotosintesi", "Fotosintesi spiegata semplice", "it", "Bambini/Scuola", "enciclopedia",
             "Le piante usano luce del sole, acqua e anidride carbonica per produrre zuccheri e rilasciare ossigeno. E il modo in cui quasi tutta la vita sulla Terra riceve energia.",
             "Testo campione originale (nella V1: selezione Wikipedia CC BY-SA)", "CC BY-SA 4.0"),
    Document("guide-photosynthesis", "Photosynthesis in simple words", "en", "Kids/School", "encyclopedia",
             "Plants use sunlight, water and carbon dioxide to make sugars and release oxygen. It is how almost all life on Earth gets energy.",
             "Original sample text (V1: Wikipedia selection CC BY-SA)", "CC BY-SA 4.0"),
    Document("guida-bici", "Foratura bici: riparare la camera d aria", "it", "Auto/Bici", "guida",
             "Togli la ruota, smonta un lato del copertone, estrai la camera d aria, gonfiala poco e trova il foro in acqua o ascoltando. Carteggia, applica colla e toppa, rimonta controllando che dentro il copertone non restino spine o vetri.",
             "Guida originale HiddenBytes (campione spike)", "CC BY-SA 4.0"),
    Document("guida-mappa", "Orientarsi con mappa e bussola", "it", "Outdoor/Mappe", "guida",
             "Orienta la mappa con la bussola, individua due punti noti, segna dove sei e la direzione da seguire. La mappa regionale offline del pack usa dati OpenStreetMap, attribuzione sempre visibile.",
             "Guida originale HiddenBytes (campione spike)", "CC BY-SA 4.0"),
    Document("dizionario-acqua", "acqua = water", "it", "Dizionario", "dizionario",
             "acqua: water. Esempio: acqua potabile = drinking water. Nella V1 dizionario IT-EN da sottoinsieme libero Wiktionary.",
             "Campione originale (V1: Wiktionary CC BY-SA)", "CC BY-SA 4.0"),
]
