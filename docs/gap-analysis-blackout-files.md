# Gap analysis — Lanterna vs The Blackout Files
> Stato storico v0.9.0. Per il collaudo attuale consultare [avanzamento](avanzamento.md).

**Data:** 1 gennaio 2027 · **Lanterna:** v0.9.0 · **Riferimento:** post
Instagram segnalato da Daniele (https://www.instagram.com/p/DhOyBJVgvEY/)
e pagina prodotto, fatti verificati il 1 gennaio 2027 in
`docs/requisiti-v0.3.md`. Prodotto originale: non copiare nome, testi,
guide, selezione o identità del riferimento.

## Confronto onesto

| Dimensione | The Blackout Files | Lanterna v0.9.0 | Gap |
|---|---|---|---|
| Prezzo/modello | $29.99 una tantum, aggiornamenti inclusi, garanzia 14 giorni | Gratis per sempre, GPL-3.0, repo pubblico | **Vantaggio nostro**; manca pagina pubblica che lo spieghi |
| Lingua | Inglese, dizionario EN↔46 lingue | Bilingue IT/EN, dizionario IT completo + Simple EN | **Vantaggio nostro** in IT; dizionario multilingue loro più ampio |
| Contenuti | >1M articoli/guide/manuali/ricette/giochi dichiarati, ~30 GB | 1.839.802 articoli pack verificati + 220 curati, 1,87 GB | **Numeri nostri superiori e misurati**; loro guide originali con immagini e manuali più profondi |
| Fonti | Wikipedia, Wikibooks, Appropedia, Stack Exchange, Wiktionary | Wikipedia IT/Simple, Medicina IT/EN, Wikizionario, Cooking/DIY curato | Mancano Wikibooks, Appropedia verificata, Wikijunior/bambini |
| Mappe | Offline gratuite 193 paesi/regioni dichiarati | Mappa regionale OSM luoghi+SVG, qualsiasi bbox da CLI | **Gap vero**: niente scelta regione da UI, tile, routing |
| Piattaforme | Windows & Mac, browser | Linux eseguibile provato; Win/Mac script+CI pronta | **Gap vero**: binari Win/Mac e firma assenti |
| Installazione | Download immediato, ~70 GB liberi per scompattare, zero fatica dichiarata | setup_all/choose_packs da terminale, scelta granulare | **Gap vero**: wizard senza terminale |
| Ricerca | Unica su tutto | Unica Core+ZIM+vault+mappa, gate 50/50 | Pari; loro UX lettore probabilmente più rifinita, non verificata da noi |
| Telefono | Solo per comprare | Rete domestica con codice abbinamento | **Vantaggio nostro** |
| Documenti personali | Assenti | Vault locale cercabile, escluso da USB di default | **Vantaggio nostro**; mancano PDF/OCR/backup cifrato |
| Giochi | Inclusi dichiarati | Assenti | **Gap vero**: pack HiddenBytes offline |
| Aggiornamenti | Futuri inclusi nel prezzo | Catalogo pack aggiornabile a mano | **Gap vero**: check aggiornamenti + rollback |
| USB | Sta su 32 GB | Export guidato verificato 1,87 GB, vault escluso | Pari/meglio; manca guida exFAT e robustezza |
| Fiducia | Garanzia, pagina vendita, follower | Fonti/licenze/checksum visibili, codice aperto | Manca pagina pubblica, nome verificato, release GitHub |
| Scelta contenuti | Pacchetto unico 30 GB | Granulare per pack + preset | **Vantaggio nostro** |

## Lettura

Il riferimento vende selezione, compressione e zero fatica su contenuti
in gran parte liberi. Lanterna ha già più articoli misurati in un
quindicesimo dello spazio, bilingue, gratis, con telefono e vault.
I gap che contano per una famiglia non tecnica sono tre: **zero fatica**
(wizard + eseguibili firmati), **profondità pratica** (guide originali
con immagini, Wikibooks/Appropedia/bambini, giochi) e **mappe vere**
(regione da UI, tile, routing). Il resto è distribuzione e fiducia:
nome, release, pagina pubblica, aggiornamenti.

## Priorità

- **P0** Wizard primo avvio senza terminale + scelta granulare in UI
- **P0** Eseguibili Windows/macOS via CI nella chiavetta
- **P1** Giochi HiddenBytes offline + contenuti bambini/scuola
- **P1** Mappe: scelta regione, tile vettoriali, routing
- **P1** Aggiornamenti con rollback
- **P2** Guide originali IT con immagini, Wikibooks/Appropedia audit
- **P2** Vault PDF/OCR/backup cifrato, accessibilità
- **P2** Nome definitivo, release, pagina pubblica

Prompt di esecuzione: `docs/opus-prompt-chiavetta-completa.md`.

## Decisioni M0 · 1 gennaio 2027

Vedi [matrice delle fonti](riferimenti-soluzioni.md). Priorità al primo avvio da browser con selezione e spazio visibile (Kolibri/Kiwix). Distinguere mappa e grafo stradale (PMTiles/Valhalla), verifica del file e autenticità dell'edizione (TUF). Mantenere copia precedente (OSTree). Le decisioni non attestano implementazione.
