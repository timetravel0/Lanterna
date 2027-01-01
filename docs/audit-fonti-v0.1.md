# Audit fonti — Libreria offline gratis e open source
**Data:** 1 gennaio 2027 · **D1 approvata:** bilingue IT/EN casa/famiglia, Core leggero gratis
**Stato:** audit preliminare licenze/dimensioni, nessuna fonte ancora inclusa

## Verdetto in una riga

Il Core ≤4 GB è fattibile **solo con selezione curata e pipeline propria**:
i file ZIM interi sono troppo grandi (Wikipedia IT mini ~3,3 GB da sola).
Gli ZIM interi diventano **pack opzionali** per chi ha spazio.

## Dimensioni verificate (edizioni 2026, cambiano a ogni snapshot)

| Fonte | Dimensione | Licenza | Uso proposto |
|---|---:|---|---|
| Wikipedia IT all maxi (testo+immagini) | ~25 GB | CC BY-SA | pack opzionale “Enciclopedia IT completa” |
| Wikipedia IT all nopic (testo) | ~10 GB | CC BY-SA | pack opzionale |
| Wikipedia IT all mini (introduzioni) | ~3,3 GB | CC BY-SA | pack opzionale, fuori dal Core |
| Wikipedia IT top mini (selezione) | ~114 MB | CC BY-SA | **Core: base enciclopedica IT** |
| Wikipedia EN all maxi / nopic / mini | ~119 / 49 / 13 GB | CC BY-SA | fuori ambito Core; maxi mai predefinito |
| Simple English all maxi | ~2,9 GB | CC BY-SA | pack opzionale Bambini/Scuola EN |
| Simple English all mini | ~506 MB | CC BY-SA | candidato Core se selezionato ulteriormente |
| Wikipedia EN top maxi (50k voci) | ~6,5–7,2 GB | CC BY-SA | pack opzionale |
| Medicine EN mini / maxi | ~166 MB / ~1,7 GB | CC BY-SA | mini candidato Core (con disclaimer); maxi opzionale |
| Stack Exchange DIY (Home Improvement) | ~1,9–2,1 GB | CC BY-SA 2.5/3.0/4.0 per data post | Core: sottoinsieme curato top Q&A; intero = pack Casa |
| Stack Exchange Gardening | ~0,9 GB | CC BY-SA per data post | sottoinsieme Core / pack Giardino |
| Stack Exchange Cooking | ~0,2–0,24 GB | CC BY-SA per data post | **Core candidato intero o quasi** |
| Wiktionary EN nopic | ~13,8 GB | CC BY-SA | fuori Core: dizionario IT↔EN da sottoinsieme |
| Wikivoyage EN maxi | ~1,0 GB | CC BY-SA | pack opzionale Viaggi/Outdoor |
| Wikibooks | variabile per lingua/libro | CC BY-SA 4.0 + GFDL | selezione libri pratici/bambini, verifica per libro |
| Appropedia | da misurare ZIM | CC BY-SA 4.0 default, eccezioni per pagina | selezione casa/energia/acqua, verifica eccezioni |
| OpenStreetMap Italia PBF / UK PBF | ~2,1 GB / ~2,2 GB grezzi | ODbL, attribuzione | mai interi nel Core: estratto regione in tile vettoriali |
| OSM sotto-regioni IT PBF | ~207–600 MB grezzi | ODbL | base per pack mappa regionale |
| OSM Greater London PBF | ~125 MB grezzi | ODbL | esempio: mappa locale leggera è fattibile |
| Project Gutenberg completo | ~206 GB ZIM | pubblico dominio (verifica per testo/paese) | solo selezione libri bambini/classici |
| iFixit / Khan Academy | — | CC BY-NC-SA | **esclusi** da Core e pack ufficiali |

Note licenze:
- Stack Exchange: attribuzione obbligatoria con sito d'origine, link alla
  domanda, nome autore e link profilo per ogni Q&A riusata.
- Wikimedia: testo CC BY-SA; **media con licenze varie** — filtrare solo
  media liberi compatibili e registrare credito per file.
- Appropedia: default CC BY-SA 4.0 ma esistono eccezioni approvate e
  contenuti esterni incorporati: verifica per pagina inclusa.
- OpenStreetMap: ODbL, attribuzione “© OpenStreetMap contributors”
  sempre visibile sulla mappa, anche offline.
- Kiwix/libzim: software GPL-3.0; riuso in reader proprio ha conseguenze
  sulla licenza del codice (decisione D4/D8).

## Budget Core proposto (≤4 GB, obiettivo 1,5–2,5 GB)

| Componente | Budget |
|---|---:|
| Guide originali IT/EN + schede stampabili + immagini | 50–150 MB |
| Wikipedia IT top/selezione pratica testo completo | 200–500 MB |
| Simple English selezione bambini/scuola | 200–500 MB |
| Salute di base (selezione IT + medicine mini EN) | 200–400 MB |
| Cooking SE + DIY/Gardening sottoinsiemi top Q&A | 300–600 MB |
| Dizionario IT↔EN da sottoinsieme Wiktionary/wordlist libere | 50–150 MB |
| Mappa una regione (tile vettoriali da OSM) | 100–500 MB |
| Giochi HiddenBytes offline + reader + indice ricerca | 50–200 MB |
| **Totale obiettivo** | **~1,2–3,0 GB** |

Margine tenuto libero per crescita guide e indice. Se un componente sfora,
si taglia la selezione, non si alza il tetto senza decisione di Daniele.

## Conseguenze architetturali

1. **Pipeline di selezione propria e aperta** (script nel repo): scarica
   snapshot, filtra per criteri dichiarati (domande reali, qualità, licenza
   media), costruisce pack con manifesto fonte/licenza/data/checksum.
2. **Reader proprio leggero** per Core/pack curati (ricerca unica IT/EN,
   ranking pratico, vault, rete domestica): è il nostro valore, Kiwix non
   lo fa con questo taglio casa/famiglia bilingue.
3. **Interoperabilità ZIM opzionale:** importare ZIM interi come pack
   aggiuntivi (Wikipedia IT mini/nopic, Simple EN maxi, DIY intero) —
   da decidere se via libzim (GPL-3.0) o rimandando all'app Kiwix esistente.
4. **Aggiornamenti per pack**, mai riscaricare tutto; snapshot datati e
   dichiarati in interfaccia.

## Residuali audit

- Dimensioni ZIM da catalogo/listini dicembre 2026: riverificare alla build.
- Selezione IT salute/casa: disponibilità e qualità da misurare con le
  50 domande reali (gate), non assunte.
- Dizionario IT↔EN: fonte libera migliore da scegliere nello spike.
- Mappe: formato tile, ricerca luoghi offline e dimensione regione tipo
  da misurare nello spike (Italia regione + UK contea come campioni).
- Media Wikimedia: filtro licenze per file da automatizzare e testare.
- Nessun parere legale: manifesto licenze revisionato prima del lancio.
