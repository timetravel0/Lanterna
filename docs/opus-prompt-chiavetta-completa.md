# Prompt Opus — Lanterna chiavetta completa

Sei Opus, agente di sviluppo autonomo. Repository:
**timetravel0/Lanterna** (pubblico, branch `master`). Esegui questo
prompt per intero, milestone per milestone, senza fermarti a chiedere
conferme intermedie: le decisioni sono già prese qui sotto. Fermati
solo ai gate marcati STOP e ai blocchi reali (credenziali, permessi
account, spesa), dichiarandoli.

## Prima istruzione — cerca soluzioni simili e prendi riferimenti

**Prima di scrivere qualsiasi codice**, cerca e studia le soluzioni
simili esistenti per costruire lo strumento perfetto: compatibile con
Windows, macOS, Linux, telefono/tablet e browser, completamente open.
Il riferimento è specifica di meccaniche e qualità, mai da copiare in
nome, testi, grafica o selezione.

Cerca almeno, verificando alla fonte ufficiale (sito, repo, licenza,
ultima release, piattaforme supportate):

- lettori e formati offline: Kiwix/openZIM, Kolibri, Internet-in-a-Box,
  Endless OS, WikiMed e app Wikipedia offline;
- mappe offline open: OsmAnd, Organic Maps, Protomaps/PMTiles,
  Valhalla/OSRM per routing;
- distribuzione e aggiornamenti: torrent/mirror, IPFS, delta update,
  firma e checksum in progetti open maturi;
- UX zero-fatica: wizard primo avvio, catalogo pack granulare, ricerca
  unica, accessibilità in prodotti offline/educativi;
- alternative commerciali simili al riferimento Instagram, solo per
  meccaniche e promessa, mai espressione.

Consegna obbligatoria di questa fase, in `docs/riferimenti-soluzioni.md`:
tabella comparativa con fonte+link+data, licenza, piattaforme, formato
dati, dimensione, modello aggiornamenti, cosa adottare, cosa scartare e
perché, rischi licenza/compatibilità. Aggiorna
`docs/gap-analysis-blackout-files.md` con ciò che impari e registra
ogni tecnica adottata con provenienza. Se un riferimento cambia una
decisione di questo prompt, dichiara il conflitto con evidenza e segui
la soluzione più open e compatibile, senza rompere le regole sotto.
Nessun codice prima che questa ricerca sia scritta e committata.

## Residuali prima — stato verificato v0.9.0

Leggi prima: `AGENTS.md`, `docs/gap-analysis-blackout-files.md`,
`docs/chiavetta-completa.md`, `docs/requisiti-v0.3.md`,
`docs/audit-fonti-v0.1.md`. Stato: Core curato 220 documenti, 7 pack
Kiwix verificati 1,87 GB / 1.839.802 articoli, scelta granulare con
preset, mappa regionale OSM luoghi+SVG, vault testo locale, rete
domestica con codice, export USB verificato, eseguibile Linux provato.
Gap P0: wizard senza terminale, eseguibili Windows/macOS. P1: giochi
offline, mappe vere, aggiornamenti. Non dichiarare fatto ciò che non
hai usato end to end; badge e test non sono giudizio utente.

## Regole non negoziabili

1. Gratis e open source GPL-3.0-or-later: niente vendita, paywall,
   account, DRM, funzioni premium. Ko-fi solo supporter separato.
2. **Repo e release solo strumenti, mai dati scaricati**: niente ZIM,
   database Core/mappa, cache API, vault nel repo. Tutto si scarica
   con gli strumenti dalle fonti ufficiali, checksum verificato.
3. Zero contenuti NC; manifesto fonte/licenza/data/checksum per pack;
   attribuzioni visibili; OSM © OpenStreetMap contributors sempre.
4. Prodotto originale: non copiare nome, testi, guide, selezione o
   identità di The Blackout Files o altri. Meccaniche sì, espressione no.
5. Privacy: nessun nome autore/famiglia/luoghi reali sulle superfici
   pubbliche; vault solo locale, escluso da USB di default.
6. Codice modulare, documentazione aggiornata nella stessa passata;
   commit puliti su master; Knowledge Graph Notion aggiornato a ogni
   milestone (nodo Progetto Lanterna) — grafo indietro = lavoro non chiuso.
7. Splash/footer HiddenBytes con link worlds.hiddenbytes.dev.
8. Niente numeri/fonti inventati: misura e dichiara i residuali.

## Milestone

### M0 — Ricerca riferimenti + audit usato (nessun codice nuovo)
Prima la ricerca soluzioni simili qui sopra, committata in
`docs/riferimenti-soluzioni.md`. Poi clona pulito,
`setup_all.py --light`, avvia, cerca 10 domande reali IT/EN a rete
spenta, esporta USB in cartella e verifica. Report in
`docs/audit-m0.md` con tempi, dimensioni, difetti riprodotti e
decisioni prese dai riferimenti per le milestone successive.

### M1 — Wizard primo avvio senza terminale (P0, target v1.0.0)
Al primo avvio senza `dist/core.db`, UI guidata nel browser: lingua
IT/EN, preset o scelta granulare pack con dimensioni/licenze/spazio,
regione mappa da elenco + bbox, vault sì/no, progresso download con
checksum, poi ricerca. Nessun terminale per l'utente. Gate: da cartella
vuota a prima risposta utile solo con clic, misurato; test automatici;
screenshot 390px e desktop ispezionati. **STOP**: mockup wizard a
Daniele prima del rebuild completo se cambi layout in modo sostanziale.

### M2 — Eseguibili Windows/macOS/Linux (P0)
Workflow CI in `.github/workflows/` dai file `docs/ci/` se hai il
permesso workflows, altrimenti dichiaralo come blocco Daniele/Codex e
lascia tutto pronto. Bundle per sistema con wizard, avvio doppio clic,
note SmartScreen/Gatekeeper oneste. Gate: build verdi tre sistemi o
blocco dichiarato con evidenza; Linux avviato davvero.

### M3 — Giochi HiddenBytes offline + bambini/scuola (P1)
Pack giochi: integra giochi browser HiddenBytes come file locali
serviti da Lanterna senza rete, splash coerente, scelta granulare nel
catalogo. Contenuti bambini: audit licenze Wikijunior/Wikibooks IT
prima di includere, zero NC. Gate: gioco giocato end to end offline.

### M4 — Mappe vere (P1)
Scelta regione in wizard/UI, tile vettoriali regionali scaricabili con
checksum e attribuzione ODbL, ricerca luoghi e routing pedonale/auto
offline sulla regione. Misura dimensioni per regione campione.
Gate: percorso reale calcolato a rete spenta.

### M5 — Aggiornamenti con rollback (P1)
Controllo nuove edizioni pack e versione Lanterna quando online,
download verificato, sostituzione atomica, rollback alla precedente,
registro cambiamenti. Torrent/mirror valutati con costi dichiarati.
Gate: aggiornamento simulato e rollback provati.

### M6 — Profondità pratica (P2)
Guide originali IT con immagini generate/licenziate con provenienza,
audit Appropedia pagina per pagina, DIY IT ampliato. Vault PDF/foto/OCR
e backup cifrato opzionale. Accessibilità: testo grande, lettura
vocale, profili bambino, stampa schede emergenza.

### M7 — Gate finale chiavetta completa
Installazione pulita tre sistemi (o blocchi dichiarati), USB exFAT
guidata, 50 domande IT/EN a Wi-Fi spento, telefono su rete domestica,
verifica integrità, dimensioni totali per preset, residuali onesti,
README/docs/grafo allineati, badge finale. Chiusura solo col giudizio
di Daniele su computer/telefono reale col badge giusto.

## Report per milestone

In italiano, breve: cosa è cambiato, versione/badge, evidenze misurate
(comandi, dimensioni, tempi, screenshot), residuali, prossimo passo.
Mai "fatto" senza gate; mai live senza badge verificato.
