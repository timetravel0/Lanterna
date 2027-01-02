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

## M6
Tre schede originali (divisori, fodera, semi) con schemi vettoriali disegnati in reading.py da misure delle guide. Testo e grafica HiddenBytes CC BY-SA 4.0. Profilo Scuola limitato a guide originali, non parental control. Stampa, testo grande, sintesi solo con voce locale disponibile.

PDF testuali via pypdf. Foto via Tesseract installato separatamente, LANTERNA_OCR=ita se disponibile. PDF scansiti senza testo esclusi. Il wizard indicizza dist/vault, il CLI permette un'altra cartella. Indice locale in chiaro. Per copie cifrate dei file originali usare python tools/vault_cli.py backup CARTELLA ARCHIVIO e restore ARCHIVIO NUOVA_CARTELLA. Password di almeno 12 caratteri richiesta al terminale. Scrypt e AES-GCM, archivio in memoria per piccoli vault. 13 test, inclusi ripristino, password errata ed esclusione da ricerca condivisa.

Audit 1 gennaio 2027. [Licenza generale Appropedia](https://www.appropedia.org/Appropedia:Licensing/Documentation_licenses) CC BY-SA 4.0 salvo eccezioni. [Composting](https://www.appropedia.org/Composting) esclusa, immagini e relative attribuzioni non convalidate. [Rainwater harvesting](https://www.appropedia.org/Rainwater_harvesting) esclusa, provenienza dei contributi e media da verificare prima della traduzione. Nessun contenuto importato. Prossimo passo collaudo USB.

## M7 · verifica del 1 gennaio 2027, RC aperta

- 14 test con python -m pytest -q. Setup ampliato con python tools/setup_all.py --light su cartella con cache, 101,914 s. Overpass 503, recupero automatico con la diversa regione alpina predefinita, solo quando non viene indicata una zona esplicita. 223 documenti e 365 luoghi. Non sostituire una regione richiesta con quella campione.
- Eseguibile Linux di 53224624 byte. Avvio con directory dati vuota a 390 e 1280 px. Prima risposta dalla schermata iniziale in 1,12 e 1,19 s con Leggera senza ampliamento. Modalità LAN testata da loopback con codice, nessun risultato privato.
- Export Linux in cartella con Core ampliato, regione alpina e Wiktionary Simple. python tools/verify_usb.py ha verificato 70 file, 97679287 byte, zero corrotti. Binario avviato dalla copia, badge 1.0.0-rc1 e core_ready true, ricerca e pagina percorsi verificate. Le dimensioni della copia includono la documentazione al momento della prova.
- python tools/offline_gate.py sulla copia ha trovato 50/50 documenti attesi nei primi tre, media 3 ms. Blocco socket via audit Python, non prova fisica a Wi-Fi spento. Il test non valida le risposte sanitarie. Verificati anche PDF testuale e immagine PNG con Tesseract inglese, 2 file su 2 ritrovati.
- Workflow presente su master. Il connettore GitHub non riporta run per f1fcb86, API pubblica limitata. Build Windows/macOS non verificate. Mancano chiavetta exFAT fisica, telefono reale, verifica delle voci installate, prova di tutte le edizioni complete e valutazione utente. Nessuna promozione a stabile prima del collaudo reale.

### Spazio per preset

Base campione Linux senza ZIM opzionali né registro 66298056 byte. Extra da size nei dieci Metalink .meta4 ufficiali di Kiwix, 1 gennaio 2027. Totali calcolati, esclusi registro, overhead filesystem e copie precedenti. Solo il dizionario Simple è stato scaricato durante il collaudo.

| Preset | Extra byte | Totale indicativo GB decimali |
|---|---:|---:|
| Leggera | 0 | 0,066 |
| Casa | 630726751 | 0,697 |
| Famiglia | 1870259110 | 1,937 |
| Completa | 5010218875 | 5,077 |

La dimensione del wizard è una stima arrotondata per eccesso per ogni pack. Restano da completare catalogo interamente bilingue, ripresa parziale dei file, interfaccia di rollback e backup, visualizzazione cartografica delle tile, regioni stradali multiple pronte all'uso e validazione editoriale. Il backup riguarda gli originali, non rende cifrato l'indice nella cartella locale.

## M8 · 1.0.0-rc2
La pagina locale /packs permette controllo online, verifica SHA-256 dei pacchetti registrati, aggiornamento o riparazione con ultima edizione e rollback se esiste la copia precedente. Per un download interrotto riselezionare il pacchetto nel wizard. Il file parziale è isolato per digest, il server deve accettare Range per evitare la ripartenza da zero. Se l'edizione cambia il vecchio parziale resta da rimuovere. Spazio verificato sul residuo quando il server dichiara la dimensione. Provati HTTP 200, 206 e trasferimento troncato simulati. Nuovo job Intel macOS. Nessun esito CI disponibile per il precedente master. Restano da validare i sistemi non Linux e la riparazione di un supporto fisico.

## M9 · 1.0.0-rc2
Nel wizard scegliere la regione alpina o costiera, poi aprire Percorsi. La mappa legge le tile vettoriali locali e permette zoom, trascinamento, selezione A/B, ricerca dei luoghi e degli indirizzi su nodi OSM, preferiti nel browser e salvataggio GPX. Su una vecchia regione reinstallare i dati per costruire la tabella degli indirizzi. Una sola regione attiva per volta. © OpenStreetMap contributors · ODbL 1.0. Le edizioni Geofabrik sono vincolate al digest nel codice. Una nuova edizione richiede aggiornare il digest dopo verifica.

La posizione richiede autorizzazione esplicita del browser e contesto sicuro. Sulla LAN HTTP selezionare il punto manualmente. Le coordinate dei due estremi sono inviate al server Lanterna per il calcolo, in chiaro sulla LAN. Usare soltanto una rete fidata. Il percorso è indicativo. Il grafo esclude collegamenti oltre 400 m dal punto scelto e non implementa tutte le restrizioni, la guida svolta per svolta, alternative o curve di livello. Restano aperti il catalogo esteso e la ricerca degli indirizzi sulle sagome degli edifici.

Prova Linux sul binario da 53235960 byte. Regione costiera scaricata con SHA-256 verificato, roads.db 1712128 byte, 545 luoghi e 248 indirizzi. Chromium a 390 px, posizione simulata, percorso a piedi 1332 m con 99 punti e download GPX. Accesso LAN testato in loopback con e senza codice. 19 test verdi e 50/50 al gate offline Python. Nessuna certificazione GPS fisica o build non Linux.

## M10 · 1.0.0-rc3
I titoli ZIM aprono /read. Il lettore segue redirect e link interni, mantiene il codice LAN e serve risorse locali dai soli archivi abilitati. In Chromium 390 px aperta la voce Wiktionary bread crumbs e seguito il link a singular. 21 test verdi. Vista di lettura semplificata senza script, stili originali, SVG attivo e risorse esterne. Nessuna garanzia di fedeltà per pagine interattive. Prossima verifica ranking tra fonti.

## M11 · ricerca federata
Ricerca lessicale, espansione IT/EN e punteggio condiviso tra Core, archivi, luoghi e documenti locali. Il profilo scuola ora include le categorie bilingui. Nella regione alpina sia farmacia sia pharmacy mostrano sei luoghi. Gate originale 50/50. tools/audit_queries.py ripete le dieci riformulazioni della RC2, da 6/10 a 10/10 tra i primi tre. Le domande hanno guidato la taratura, non costituiscono un test indipendente. Non è ricerca semantica con embedding. Restano da misurare precisione su domande nuove e tempi con tutti gli archivi attivi.

## M12 · distribuzione RC3
Server concorrente. tools/smoke.py copia solo il binario in una cartella vuota con spazi nel nome, prepara il Core dal servizio locale, controlla cinque richieste simultanee, pagina pacchetti e lettura ZIM e ripete dopo il riavvio. Passato su Linux. CI configurata per eseguire lo stesso test e produrre ZIP, sorgenti e SHA-256. Codifica UTF-8 esplicita nei manifesti e nella cache. Nessuna build Windows/macOS certificata finché non risultano esecuzioni verificabili.

## M13 · catalogo e verifica finale RC3
Catalogo JSON validato per 12 pack, quattro preset e due regioni. Sul binario Linux verificato un catalogo alternativo a 390 px e la ricerca dalla cartella vuota. Con dati reali il primo risultato bread apre la voce e il link General Australian. Pacchetti attivabili, disattivabili e rimovibili localmente, oltre a verifica, aggiornamento e rollback. 25 test automatici superati. Le edizioni precedenti possono rimanere sul disco dopo la rimozione.

Dopo la taratura, tools/check_paraphrases.py ha misurato 6/10 nei primi tre su dieci nuove domande. Mancati irrigazione in assenza, scarico lento, blackout e fotosintesi in inglese. Campione piccolo, non una stima della precisione generale. Non sono state apportate modifiche ai pesi dopo la prova. La verifica su 1000 domande e il collaudo hardware restano aperti.

## M18 anticipata · 1.0.0-rc4 · 2 gennaio 2027
MiniLM multilingue ONNX quantizzato, 384 dimensioni, media dei token escluso padding e normalizzazione. Si indicizzano titolo e inizio del testo del Core, entro 128 token. I primi otto candidati semantici con similarità di almeno 0,32 partecipano alla fusione dei ranghi. ZIM, mappe e vault mantengono la ricerca lessicale. Il profilo Scuola usa il suo filtro separato. Nessun modello generativo. M14–M17 rimangono aperte.

Linux x86_64, Core ampliato 223 documenti. Modello e tokenizer 127535388 byte, indice 344818 byte. Preparazione con file già scaricati 4,72 s. tools/semantic_benchmark.py blocca le connessioni Python e misura le stesse domande su entrambi i motori. Conteggi del documento atteso, non valutazioni sulla correttezza dei contenuti.

| Serie | Lessicale primo / primi tre | Ibrida primo / primi tre |
|---|---:|---:|
| Audit RC2, 10 | 8 / 10 | 7 / 10 |
| Riformulazioni RC3, 10 | 6 / 6 | 7 / 8 |
| Nuove IT/EN, 20 | 5 / 10 | 9 / 16 |

Sulle nuove domande mediana a caldo 4,0 ms lessicale e 7,8 ms ibrida. Prima query ibrida nella serie di audit circa 632 ms. Test storico 50/50 con modello attivo. Il campione è piccolo, costruito sul contenuto disponibile. Il miglioramento non è uniforme. Mancano il benchmark esteso, il test ARM e la misura su macchine con poca RAM.

Collaudo finale Linux. 28 test superati. Binario in cartella pulita con riavvio e cinque client simultanei. Dal browser a 390 px scaricati entrambi i file da zero su un Core già pronto, creato l'indice, eseguita una ricerca e ripristinata la modalità leggera. Corretto il packaging di una risorsa TLS richiesta da questa distribuzione Python. Copia USB simulata con modello attivo verificata, 90 file integri, 243422929 byte prima delle ultime note di collaudo. Nessun peso o dato scaricato nella release.

## M14 · 1.0.0-rc5 · 2 gennaio 2027

[Valhalla](https://github.com/valhalla/valhalla) tramite pyvalhalla 3.9.3, [licenza MIT](VALHALLA-LICENSE.txt). Compilazione locale con valhalla_build_tiles. Il server conserva una sola istanza del motore e serializza le chiamate di routing. Le indicazioni sono in italiano. Il browser carica le tile visibili, due richieste in parallelo, e conserva quelle visitate. La ricerca e la visualizzazione usano ancora la cartografia di Lanterna. Le regioni del catalogo sono fissate al 31 dicembre 2026 e corrispondono ai digest RC4. © OpenStreetMap contributors · ODbL 1.0.

Prove Linux x86_64 sullo stesso estratto alpino da 3532517 byte e sulle stesse coordinate. Grafo Valhalla aggiuntivo 4669824 byte. Confronto con tools/compare_routing.py dopo una prima chiamata, mediana delle cinque successive. Misure del solo calcolo locale, senza browser. Il motore base minimizza la distanza, Valhalla usa costi per profilo.

| Profilo | Base | Valhalla | Base ms | Valhalla ms | Indicazioni |
|---|---:|---:|---:|---:|---:|
| A piedi | 2833 m | 2847 m | 298,58 | 3,30 | 9 |
| Auto | 2847 m | 2850 m | 109,03 | 2,53 | 7 |
| Bici | assente | 3366 m | — | 2,45 | 16 |

Prima chiamata Valhalla a piedi 88,44 ms. Percorso alternativo a piedi 3150 m, selezione ed export GPX testati. Risultati specifici di un tragitto, senza verifica sul terreno. Binario Linux 94259424 byte, avvio in cartella vuota con download e creazione grafo dal wizard. Test da Chromium a 390 px e da export USB simulato con 92 file verificati prima delle note finali. 31 test automatici e gate ricerca 50/50.

Limiti aperti: una regione attiva, importazione grafica in memoria e zoom nativo 12, memoria delle tile visitate senza tetto, nessuna guida GPS continua o verifica dal vivo delle condizioni. I grafi precedenti possono occupare spazio residuo. Da provare su regioni estese, telefono, exFAT, Windows e macOS. Per Mac Intel il requisito pyvalhalla è escluso per assenza di wheel x86_64 in questa versione. Su Apple Silicon la wheel richiede macOS 15 o successivo. Il motore base resta disponibile sulle vecchie mappe. Nessuna promozione a stabile.
