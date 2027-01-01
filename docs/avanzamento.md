# Avanzamento chiavetta · 1.0.0-rc1

## M1
Wizard locale su /setup, lingua e preset, bbox, vault, spazio e avanzamento per fase. Da cartella vuota con Leggera senza rete esterna, Chromium 390/1280 px, prima risposta Pane senza forno in padella in 1,11/1,21 s automatizzati dalla prima schermata. 10 test verdi. Verificato il badge RC. Il Core locale iniziale include le guide, selezionare ampliamento per le API. Ricerca LAN senza vault. Da completare traduzioni catalogo, ripresa dei singoli download e test delle fonti live. Prossimo passo bundle.

## M2
Linux PyInstaller 26332616 byte. Ricerca via eseguibile in 1,08/1,14 s dal wizard. Windows e macOS non certificati. Vedi bundle.md. Prossimo passo giochi.

## M3
Due giochi originali GPLv3+ in games.html selezionabili separatamente nel wizard. Nessun asset di terzi. Chromium offline ha completato In ordine da 1 a 9 con vittoria. Coppie da provare manualmente. Non sono port dei titoli preesistenti. La scelta abilita i link, il sorgente è incluso nel bundle.

Audit 1 gennaio 2027 [Wikijunior IT](https://it.wikibooks.org/wiki/Wikijunior). La pagina di progetto cita GFDL. Prima di includere un modulo servono revisione, cronologia, attribuzioni e verifica separata di ogni immagine. Nessun modulo importato, nessuna eccezione NC. Rimangono le guide scuola originali. Prossimo passo mappa.

## M4
Regione alpina nel wizard. Estratto Geofabrik OSM 3532517 byte verificato contro MD5 pubblicato e SHA-256 fissato nel sorgente, 10 tile MVT a z12 e grafo in roads.db di 12050432 byte. Elaborazione da file locale in 3,86 s compresi due percorsi offline sullo stesso tragitto, 2833 m a piedi e 2847 m in auto. © OpenStreetMap contributors · ODbL 1.0. Fonte, data e checksum nel manifesto locale. Se cambia edizione il download si ferma. Usare tools/region.py URL SHA256 per un altro piccolo estratto Geofabrik verificato. Richiede RAM proporzionale al grafo.

La UI /routes mostra la traccia schematica tra luoghi, non uno sfondo cartografico interattivo. Nessuna garanzia di percorribilità, svolte e accessi condizionali incompleti. Le bbox personalizzate restano per i punti Overpass. Le tile vengono generate localmente e non scaricate già pronte. Prossimo passo aggiornamenti.

## M5
python tools/updates.py check confronta le edizioni installate e interroga le release GitHub. install CHIAVE recupera SHA-256 ufficiale Kiwix, scarica in staging e cambia registro con replace. rollback CHIAVE verifica e riattiva la copia precedente. history mostra gli eventi. Il wizard usa lo stesso installatore. Usare un solo processo di scrittura. Non aggiornare automaticamente eseguibili senza manifesto firmato. Il checksum HTTPS non equivale a firma indipendente. I file di edizioni superate restano sul disco, esclusi da ricerca ed export. Costi mirror e torrent nella matrice M0.

12 test verdi inclusi file alterato respinto, cambio edizione, rollback e ritorno. Prossimo passo accessibilità e archivio.
Prova live Simple English Wiktionary 2026-10, 31380738 byte, SHA-256 corrispondente al file .sha256 Kiwix.
