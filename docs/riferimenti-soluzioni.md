# Riferimenti e scelte per Lanterna

Consultazione 1 gennaio 2027 per tutte le righe. I link GitHub puntano alle release dei repository ufficiali (licenza nel repository). Versioni dall'endpoint releases/latest dove disponibile. Le dimensioni sono unità di pianificazione, non misure di download. ND indica assenza di una misura comparabile. Nessuna importazione di codice, marchi o contenuti.

| Fonte e versione osservata | Licenza e rischio | Piattaforme | Dati e ingombro | Aggiornamento | Decisione e motivo |
|---|---|---|---|---|---|
|[Kiwix Desktop 2.6.0](https://github.com/kiwix/kiwix-desktop/releases) e [libzim 9.9.1](https://github.com/openzim/libzim/releases)|GPLv3, diritti per archivio separati|Windows, Mac, Linux|ZIM, 1,87 GB nei sette pack storici Lanterna|nuova edizione|M1 mostrare edizione e spazio, evitare dipendenza Qt per mobile|
|[Kolibri 0.19.5](https://github.com/learningequality/kolibri/releases)|MIT, canali anche NC|server desktop/Linux, client web|canali e media, variabile|import selettivo|M1 preset espandibili e stato testuale, evitare login scolastico per la casa|
|[IIAB 8.2](https://github.com/iiab/iiab/releases)|GPLv2, separare componenti|Linux ARM/x86 e browser|moduli, variabile|amministrazione locale|M7 singolo host domestico, evitare appliance obbligatoria|
|[Endless OS](https://community.endlessos.com/c/en/releases/43) ramo 6, stabile esatta da confermare|mista per pacchetto|Linux|immagine OS, scala GB|OSTree|M5 ripristino locale, scartare cambio OS per portabilità|
|[WikiMed](https://www.kiwix.org/en/applications/) e [Kiwix Android 4.1.0](https://github.com/kiwix/kiwix-android/releases) (versione del lettore)|GPLv3 lettore, verificare media|Android|ZIM tematico, per lingua|edizioni|M3 moduli per tema, evitare app separate che frammentano ricerca|
|[Wikipedia Android](https://github.com/wikimedia/apps-android) versione store da verificare|Apache 2.0 codice, attribuire articoli|Android|liste pagine, variabile|sincronizzazione|M1 rendere visibile cosa è offline, evitare cache opaca su USB|
|[OsmAnd](https://github.com/osmandapp/OsmAnd/releases) tag 2.0.0 obsoleto, non versione store|GPLv3 con condizioni specifiche e asset separati|Android, iOS|OBF per regione, variabile|regionale|M4 selezione area e profilo, escludere asset per vincoli|
|[Organic Maps 2026.12.26-2-android](https://github.com/organicmaps/organicmaps/releases)|Apache 2.0 con eccezioni, ODbL dati|Android, iOS|MWM regionale, variabile|pacchetti|M4 luoghi locali e itinerario, evitare runtime nativo nel browser|
|[PMTiles v3](https://github.com/protomaps/PMTiles) versione formato|BSD-3 lettore, dati separati|web e server|archivio tile, dipende da zoom|sostituzione file|M4 lettura Range da localhost, non estrarre migliaia di file su USB|
|[Valhalla 3.9.3](https://github.com/valhalla/valhalla/releases)|MIT, grafo da OSM ODbL|C++ nativo, Linux|grafo a tile, ND|ricostruzione|M4 valutare profili dinamici, build pesante su PC utente|
|[OSRM 26.11.0](https://github.com/Project-OSRM/osrm-backend/releases)|BSD-2, ODbL|server C++|indici per profilo, ND|preprocessing|M4 confronto percorsi, evitare doppio indice su USB piccola|
|[Transmission 4.1.5](https://github.com/transmission/transmission/releases)|GPL, verificare componenti|desktop|torrent, payload più metadati|swarm|M5 opzionale solo con seed ufficiali, upload e IP visibile ai peer|
|[Kubo 0.43.2](https://github.com/ipfs/kubo/releases)|MIT/Apache 2.0|desktop|blocchi CID, cache extra|nuovo CID|M5 scartato per costo pinning, discovery e privacy|
|[OSTree 2026.8](https://github.com/ostreedev/ostree/releases)|LGPL, dipendenze Linux|Linux|oggetti e delta, spazio variabile|delta statici|M5 staging e versione precedente, evitare delta propri senza misure sullo ZIM compresso|
|[TUF 7.0.1](https://github.com/theupdateframework/python-tuf/releases)|MIT/Apache 2.0|Python|metadati firmati, ND|versioni e scadenze|M5 separare autenticità e checksum, evitare fiducia nel solo mirror|
|[Hotspot](https://get.kiwix.org/en/product/kiwix-hotspot/) e [Blackout Files](https://www.instagram.com/p/DhOyBJVgvEY/) scheda storica in requisiti v0.3|offerte commerciali, nessun riuso|browser LAN o supporto fisico|bundle, ND|dipende dal fornitore|M1 promessa di avvio semplice, scartare hardware imposto e selezioni proprietarie|

## Conseguenze verificabili

M1 mantiene una ricerca unica dopo la preparazione. Il nuovo percorso iniziale deve funzionare da tastiera, con etichette persistenti, stato leggibile anche senza colore e possibilità di correggere la scelta. M4 richiede un grafo oltre alle tile e attribuzione © OpenStreetMap contributors anche offline. M5 privilegia HTTPS ufficiale con mirror ammessi a parità di digest affidabile. Il traffico del mirror è pari ai byte riscaricati più overhead, il rollback richiede spazio per entrambe le copie. Nessun servizio pagato previsto. Nessun conflitto con i vincoli GPL e zero NC. Rivalutare le licenze alla versione fissata prima di distribuire componenti.
