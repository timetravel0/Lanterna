# Report spike — Libreria offline v0.1.0-spike
**Data:** 1 gennaio 2027 · **Decisione:** GPL-3.0 con libzim integrato (Daniele)
**D1:** bilingue IT/EN casa/famiglia, Core leggero, gratis e open source

## Cosa è stato costruito e provato

Spike modulare in `workspace/offline-library/spike/`:

- `content.py` — 12 documenti campione originali IT/EN con fonte/licenza/data
- `pack_builder.py` — build Core SQLite FTS5 + pack ZIM via libzim 4.1.0
  (GPL-3.0-or-later) + manifesto con checksum e zero contenuti NC
- `search.py` — ricerca unica Core + ZIM, sinonimi IT/EN, guide prima
  per domande “come faccio…”
- `server.py` — reader locale stdlib, badge v0.1.0-spike visibile,
  splash HiddenBytes con worlds.hiddenbytes.dev in basso, zero asset esterni
- `tools/run_gate.py` — gate domande reali; `tests/` — 3 test automatici

## Misure

- Core campione SQLite: **45.056 byte**; ZIM campione: **78.962 byte**
  (12 documenti: prova di meccanica, non di scala contenuti)
- Gate domande IT/EN: **12/12 nei primi 3**, primo risultato corretto
  in tutti i casi campione; media **6 ms/query** in locale
- Test automatici: **3/3 passati** (manifesto/no-NC, ricerca unificata+ZIM,
  badge/splash/zero asset esterni)
- API libzim verificate sul campo: writer con indexing, Searcher/Query,
  SearchResult path/title/snippet

## Verdetto spike

**Fattibile.** GPL-3.0 + libzim integrato regge: pack curati leggeri in
SQLite per il Core casa/famiglia e ZIM interi come pack opzionali nella
stessa ricerca. Nessun blocco tecnico emerso alla scala campione.

## Residuali dichiarati (non provati)

1. Scala reale: selezione Wikipedia/Stack Exchange vera, indice e tempi
   su pack da GB, non KB.
2. Mappa regionale OSM in tile + ricerca luoghi offline.
3. Vault personale, pack manager, rete domestica, copia USB guidata.
4. Build/installazione Windows e Mac per utente non tecnico; iPhone via
   rete domestica; giudizio di Daniele con badge.
5. Nome definitivo, repo pubblico (testo GPL completo in LICENSE),
   pipeline selezione contenuti aperta e riproducibile.
6. Gate vero: 50 domande reali ≥90% top-3 a Wi-Fi spento.

## Prossimo passo proposto

Mockup giudicabile + nome (D2), poi MVP Core con selezione reale piccola
(guide originali + Wikipedia IT top + Cooking SE) e mappa una regione.
