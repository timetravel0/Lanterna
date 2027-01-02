# Lanterna

**La biblioteca di casa, anche senza internet.**
**Your home library, even without internet.**

Lanterna è una libreria offline **gratis e open source (GPL-3.0-or-later)**,
bilingue italiano/inglese, pensata per casa e famiglia: una sola ricerca
per guide pratiche, salute di base, cucina, scuola, dizionario, mappa
della tua zona e giochi di famiglia — senza account, senza abbonamento,
senza vendere nulla.

Lanterna is a **free and open-source (GPL-3.0-or-later)** offline library,
bilingual Italian/English, built for home and family: one search for
practical guides, basic health, cooking, school, dictionary, your local
map and family games — no account, no subscription, nothing for sale.

## 1.0.0-rc5 · collaudo aperto

Percorsi offline con Valhalla per le nuove regioni supportate, indicazioni in italiano e GPX. Per aggiornare una mappa RC4 selezionare nuovamente la regione in Configura. Vedi [installazione](docs/installazione.md).

La ricerca lessicale resta predefinita. Per la ricerca ibrida apri Pacchetti e seleziona Attiva o ricostruisci. Il modello facoltativo richiede circa 128 MB e viene eseguito localmente sul Core.

[Primo avvio e USB](docs/installazione.md) · [Misure e residuali](docs/avanzamento.md) · [Build](docs/bundle.md)

Python 3.12 con dipendenze da requirements.txt oppure eseguibile locale. Il wizard propone guide senza rete, ampliamento online, mappe, giochi e vault. Windows, macOS, supporto fisico e telefono reale attendono verifica. Nessuna release stabile dichiarata.

## Storico / History

- **v0.9.0**: scelta granulare pack (catalogo, preset leggera/casa/
  famiglia/completa, pagina `/packs`) + mappa di cosa manca alla USB
- **v0.8.1**: repo e release solo strumenti, mai dati scaricati;
  `tools/setup_all.py` scarica/costruisce tutto dalle fonti ufficiali
- **v0.8.0**: copia USB guidata verificata (1,87 GB, vault escluso di
  default) + bundle release scaricabile con checksum e note
- **v0.7.0**: dizionario IT completo (784.864 voci), salute IT/EN,
  DIY curato 88 Q&A casa; totale **1.871 MB, 1.839.802 articoli**
- **v0.6.0**: Core verso 1 GB — pack Kiwix reali scaricati e verificati
  (Wikipedia IT top 119 MB/171.740 voci, Simple English 530 MB/395.241,
  Cooking SE 238 MB/59.758; totale 889 MB) nella ricerca unica
- **v0.5.0**: eseguibile singolo `lanterna` (build Linux provata,
  script Windows/macOS + CI pronta), rete domestica `--lan` con codice
  di abbinamento per telefono/tablet, `/health.json`, mappa in UI
- **v0.4.0**: mappa regionale OSM (campione Bologna centro, 342 luoghi
  utili, attribuzione ODbL), vault personale locale, pack manager con
  checksum e rimozione reversibile; gate 50/50, test 6/6
- **MVP Core v0.3.0**: 132 documenti — 36 guide originali IT/EN, 44 voci
  Wikipedia IT, 28 Simple English, 24 Q&A Cooking Stack Exchange con
  attribuzioni; pack Core 316 KB, gate **50/50 domande** nei primi 3
- **Mockup interattivo v0.2.0** approvato, in `mockup/index.html`
- **Spike v0.1.0** provato: pack curato SQLite FTS5 + pack ZIM via libzim
- Requisiti, audit fonti e report spike in `docs/`
- Nome di lavoro: verifica marchio/dominio prima del lancio pubblico
- Prossimo: MVP Core con selezione reale piccola + mappa una regione

## Architettura / Architecture

| Modulo | Responsabilità |
|---|---|
| `src/offline_library/content.py` + `guides.py` | guide originali IT/EN con fonte/licenza/data |
| `src/offline_library/pipeline.py` | selezione reale da API ufficiali con attribuzioni e cache |
| `src/offline_library/pack_builder.py` | build pack SQLite + ZIM + manifesto |
| `src/offline_library/search.py` | ricerca unica Core + ZIM (libzim) |
| `src/offline_library/server.py` | reader locale, badge, splash HiddenBytes |
| `src/offline_library/map_pack.py` | mappa regionale OSM + luoghi offline |
| `src/offline_library/vault.py` | documenti di casa, solo locali |
| `src/offline_library/pack_manager.py` | pack gratuiti verificati e reversibili |
| `src/offline_library/pack_catalog.py` | catalogo pack Kiwix gratuiti verso 1 GB |
| `tools/` | build Core/mappa, vault, pack manager, gate domande |
| `tests/` | test automatici |

Core leggero (≤4 GB) con selezione curata e pipeline aperta; contenuti
grandi (Wikipedia completa, DIY completo) come pack opzionali gratuiti.
Zero contenuti con licenza NonCommercial nei pack ufficiali; ogni pack
dichiara fonte, licenza, data e checksum.

## Installa / Install

Vedi `docs/installazione.md`: eseguibile singolo, doppio clic, nessun
account. Telefono/tablet: `lanterna --lan` e codice di abbinamento.

**Repo solo strumenti, mai dati scaricati**: pack, Core e mappa si
ottengono con un comando dalle fonti ufficiali:
`python tools/setup_all.py` (oppure `--light` per Core ampliato e mappa).

## Prova l'MVP / Try the MVP

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python tools/build_core.py
.venv/bin/python tools/run_gate.py
```

## Licenza / License

Codice GPL-3.0-or-later. Guide originali CC BY-SA 4.0. Contenuti di terzi
con le licenze dichiarate nel manifesto di ogni pack (CC BY-SA per
Wikimedia/Stack Exchange, ODbL per OpenStreetMap).

Un progetto [HiddenBytes](https://worlds.hiddenbytes.dev).
