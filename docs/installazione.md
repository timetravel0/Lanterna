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
