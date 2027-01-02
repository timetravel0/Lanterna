# Installare Lanterna (gratis, senza account)

## Modo più semplice: eseguibile singolo

Usa una build verificata per il tuo sistema in una cartella scrivibile. Istruzioni di compilazione in [bundle.md](bundle.md). Non è stata pubblicata una release stabile.

Apri Lanterna con doppio clic. Seleziona Leggera, continua senza mappa, lascia disattivato l'ampliamento via internet e premi Prepara. Cerca “pane senza forno”. I contenuti di base sono locali. Per aggiungere dati riapri Configura, scegli i pacchetti desiderati e la mappa. I dati scaricati restano in dist. L'archivio personale locale è escluso dalla rete.

## Telefono e tablet sul Wi-Fi di casa

Avvia con `lanterna --lan`: il computer mostra un indirizzo e un codice
di abbinamento a 6 cifre. Sul telefono, stesso Wi-Fi di casa, apri
quell'indirizzo. Il codice cambia a ogni avvio e va dato solo in famiglia.
Senza `--lan`, Lanterna è raggiungibile solo da questo computer.

## Da sorgente (sviluppatori)

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python lanterna.py
```

## Build eseguibili

Linux/macOS: `packaging/build.sh` · Windows: `packaging/build.ps1`.
Il workflow si trova in .github/workflows/build-release.yml.

## USB ed exFAT
Usa un supporto già exFAT con spazio per i dati, gli eseguibili e le copie di aggiornamento. Controlla il formato nelle proprietà del disco. La formattazione elimina i file, Lanterna non la esegue. Prepara una cartella vuota. In release puoi mettere lanterna.exe, lanterna-linux e lanterna-macos prima dell'esportazione. Esegui python tools/export_usb.py DESTINAZIONE e python tools/verify_usb.py DESTINAZIONE/Lanterna. Espelli dopo la verifica. Su sistemi che non consentono l'esecuzione da exFAT copia la cartella su disco e verifica nuovamente. I launcher avviano la modalità LAN, da usare solo sulla rete domestica fidata (HTTP). Per il solo computer avvia il binario direttamente.

## Avvisi onesti

Eseguibili non firmati: Windows SmartScreen e macOS Gatekeeper possono
chiedere conferma al primo avvio. La firma digitale è un residuale
dichiarato, non un paywall: Lanterna resta gratis e open source.

## RC2
Dal lettore locale apri Pacchetti per controllare, aggiornare o ripristinare le edizioni Kiwix. Per la prima installazione scegli Configura. Nel secondo passaggio seleziona una regione con percorsi, attendi la verifica e apri Percorsi dalla home. Sul telefono servito via HTTP scegli A e B toccando la mappa. Il pulsante GPS richiede un contesto sicuro. La mappa è indicativa, senza guida vocale o navigazione svolta per svolta.

## RC3 · catalogo e lettura
I titoli collegati nei risultati aprono le voci ZIM in visualizzazione semplificata. Per ritrovare i dati aggiornando la versione, posizionare il nuovo eseguibile accanto alla cartella dist esistente oppure indicarla con --data. Il pacchetto distribuito contiene solo strumenti e sorgenti.

Per aggiornare il catalogo senza ricompilazione, copiare source/src/offline_library/catalog.json accanto al binario con il nome lanterna-catalog.json, modificare la copia e riavviare. Da sorgente usare la radice del repository. Usare esclusivamente metadati fidati. Lo schema 1 richiede packs, presets e regions. Conservare le chiavi casa, leggera e alpine. Ogni preset fa riferimento a pack esistenti. Ogni regione richiede URL HTTPS Geofabrik e SHA-256 verificato. In caso di dati non validi il programma emette un avviso e carica il catalogo incluso. Il controllo di formato non certifica provenienza o licenza.

## RC4 · ricerca semantica facoltativa
Dal computer apri Pacchetti, poi Attiva o ricostruisci. Al primo utilizzo servono internet e spazio per circa 128 MB più l'indice. La modalità hybrid affianca alla ricerca lessicale i risultati semantici del Core per domande di più parole. Il modello non invia domande a servizi esterni. Se stai usando il telefono le domande passano comunque sul Wi-Fi di casa al computer.

Modalità leggera torna alla ricerca lessicale mantenendo i file per riattivazione offline. Se compare fallback controlla il Core, poi scegli Attiva o ricostruisci. La ricostruzione riutilizza i file locali verificati. L'export USB include il modello solo quando attivo. Dopo il passaggio fra ARM e x86 può essere necessario scaricare la variante adatta. Per una USB più piccola disattiva il modello prima di esportare.

Il codice e i pacchetti di distribuzione non includono i pesi. I metadati locali in dist/semantic/manifest.json registrano revisione, licenza e hash. Il modello è [paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42), Apache-2.0. Per ridistribuzioni consultare [la licenza](https://www.apache.org/licenses/LICENSE-2.0).

## RC5 · percorsi con Valhalla
Con una versione precedente conserva dist. In Configura seleziona Leggera se non vuoi scaricare altri ZIM, poi seleziona nuovamente la regione alpina o costiera con percorsi e premi Prepara. Serve internet per recuperare l'estratto. Il grafo viene costruito sul computer. Dopo la preparazione apri Percorsi, scegli A e B e premi Calcola. Il nome del motore compare accanto alla distanza. Se vedi Lanterna Basic la regione è precedente o il motore nativo non è disponibile.

Valhalla aggiunge la bici, il tempo stimato e un elenco di manovre. Tocca una manovra per centrare la mappa. Quando è disponibile un'alternativa, scegli il percorso prima di esportare il GPX. Le indicazioni sono statiche. Controlla sempre accessi, segnaletica e condizioni sul posto. Gli indirizzi esterni al perimetro scaricato possono non essere raggiungibili. Le mappe e i grafi non sono inclusi nello ZIP.
