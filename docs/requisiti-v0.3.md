# Documento di requisito — Libreria offline personale
**Versione:** 0.3 — D1 approvata + audit fonti (1 gennaio 2027)  
**Data:** 1 gennaio 2027  
**Stato:** intake / definizione requisiti, nessun prototipo approvato  
**Nome di lavoro:** da decidere (non usare il nome del riferimento)

## 1. Riferimento analizzato

Fonte segnalata da Daniele: post Instagram di **The Blackout Files**  
https://www.instagram.com/p/DhOyBJVgvEY/

Pagina prodotto collegata dal profilo: https://theblackoutfiles.com/ig

Fatti verificati il 1 gennaio 2027 su post, profilo e pagina prodotto:

- promessa: “internet personale offline” per quando la connessione cade;
- oltre **1 milione** di articoli, risposte, manuali e guide pratiche;
- una sola ricerca su tutto, apertura nel browser, **Windows e Mac**;
- circa **30 GB** installati, circa **70 GB** liberi richiesti durante lo scompattamento;
- sta su USB da **32 GB**; download digitale immediato via email;
- mappe offline gratuite per paese/regione, 193 paesi/regioni dichiarati;
- contenuti dichiarati: Wikipedia/Simple English/Wikijunior/Wikibooks, Appropedia,
  Stack Exchange, Wiktionary, manuali, ricette, giochi/domande, dizionario
  inglese ↔ 46 lingue, guide pratiche originali con immagini;
- lingua della libreria: **inglese** (dizionario multilingue a parte);
- prezzo **$29.99 una tantum**, niente abbonamento/account, aggiornamenti futuri
  inclusi, garanzia 14 giorni “funziona sul tuo computer”;
- nessun chatbot AI, per scelta dichiarata: si leggono le fonti;
- licenze citate in pagina: CC BY-SA per Wikimedia/Stack Exchange/Wiktionary,
  OpenStreetMap per le mappe.

### Lettura critica

Il riferimento vende **selezione, compressione, ricerca unica e zero fatica**
su contenuti in gran parte liberi. **Noi non vendiamo nulla** (Daniele,
1 gennaio 2027): il nostro prodotto è **gratis e open source**. Il valore
che aggiungiamo — selezione bilingue, guide originali, ricerca unica, pack
leggeri — viene restituito alla comunità con codice e pipeline aperti.

Debolezze sfruttabili, senza copiarne nome, testi, guide o identità:

1. inglese soltanto;
2. 30 GB / 70 GB per installare: pesante per laptop vecchi e per scaricare;
3. Windows/Mac soltanto, telefono solo per comprare; a pagamento;
4. taglio “preparazione all'emergenza” generico, poco familiare/domestico;
5. niente spazio per i documenti personali dell'utente;
6. aggiornamento = nuovo download, nessuna modularità dichiarata per pack;
7. nessuna integrazione con giochi/app già nostre.

## 2. Prodotto proposto — tesi

> Una libreria offline **bilingue italiano/inglese**, modulare e leggera,
> che risponde alle domande reali di casa e famiglia quando internet non c'è:
> salute di base, casa, cucina, bambini/scuola, auto/bici, giardino, mappe
> della propria zona, dizionario e giochi — con una sola ricerca, fonti e
> licenze sempre visibili, e uno spazio privato per i documenti di famiglia.

Differenziazione in una riga rispetto al riferimento:
**non “tutto internet in inglese su 30 GB”, ma “le risposte giuste per casa
tua, in italiano e inglese, in pochi GB, anche sul telefono di casa”.**

### Perché noi

- HiddenBytes ha già pubblico e linguaggio su strumenti gratuiti/open source;
- abbiamo giochi web originali (Worlds) integrabili offline come pack;
- bilingue IT/EN è già la nostra regola di formato;
- metodo: audit, gate misurati, residuali dichiarati, badge/versione visibile.

### Cosa non è

- Non è un clone: nome, testi, guide, selezione e interfaccia originali.
- Non è un chatbot AI e non promette risposte generate.
- Non è consulenza medica, legale o di emergenza: è una biblioteca di
  riferimento con disclaimer e numeri di emergenza locali.
- **È gratis, senza paywall, abbonamento, account o DRM.**
- **È open source:** codice, pipeline di costruzione dei pack e guide
  originali pubblicati in repo pubblico con licenza libera dichiarata;
  chiunque può scaricare, copiare su USB, modificare e ridistribuire
  rispettando le licenze dei contenuti.
- Supporto volontario (Ko-fi supporter HiddenBytes) resta separato e
  facoltativo: nessuna funzione sbloccata a pagamento.

## 3. Utenti e lavori da svolgere (jobs)

| Persona | Situazione | Lavoro |
|---|---|---|
| Genitore | internet giù, bambino con febbre / compito da finire | trovare in <30 secondi una guida affidabile e semplice, in italiano |
| Casa fai-da-te | tubo che perde, caldaia, elettrodomestico | procedura passo-passo con attrezzi e sicurezza |
| Famiglia preparata | blackout, viaggio, casa in campagna | mappe zona, acqua/cibo, documenti personali offline |
| Curioso / studente | niente connessione, domanda di scuola | enciclopedia semplice + approfondimento, dizionario |
| Utente HiddenBytes | ama strumenti liberi, odia abbonamenti | scaricare gratis, copiare su USB, contribuire al repo |

Criterio di successo d'uso: **una domanda reale → risposta utile in una
ricerca, Wi-Fi spento, senza istruzioni tecniche.**

## 4. Ambito

### 4.1 MVP dimostrabile (gratis e open source, come tutto il prodotto)
- Pack **Core** ≤ 4 GB scaricabili, installazione senza 70 GB temporanei;
- ricerca unica IT/EN con ranking per intenzione pratica;
- 4 aree: Casa, Cucina, Salute di base, Bambini/Scuola;
- enciclopedia semplice selezionata + dizionario IT↔EN;
- mappa offline di **una** regione scelta dall'utente;
- apertura con un clic/doppio clic, badge versione + data dei contenuti;
- pagina Fonti e licenze completa, offline;
- test “Wi-Fi spento” su Windows e Mac reali.

### 4.2 V1 completa (gratis e open source)
- Pack modulari aggiungibili/rimovibili: Casa completa, Famiglia e bambini,
  Cucina e conservazione, Outdoor e mappe, Auto/Bici/Giardino,
  Enciclopedia estesa, Giochi HiddenBytes offline;
- guide pratiche **originali** IT/EN con immagini originali/licenziate;
- schede emergenza stampabili (A4) generate dai contenuti;
- **Vault personale**: l'utente aggiunge PDF/foto/note di famiglia
  (documenti, manuali degli elettrodomestici, numeri utili) ricercabili
  in locale, mai caricati online;
- condivisione in rete domestica: dal computer, telefono/tablet di casa
  leggono la libreria via Wi-Fi locale anche senza internet;
- copia su USB guidata e verifica integrità (checksum) in un clic;
- aggiornamenti per pack (delta o pack sostituito), non riscaricare tutto.

### 4.3 Fuori ambito V1
- app native iOS/Android negli store; chatbot AI locale; sincronizzazione
  cloud; account/social; contenuti video pesanti; vendita di qualsiasi cosa, USB fisiche incluse
  (l'utente copia gratis sulla propria USB con la procedura guidata).

## 5. Requisiti funzionali

- **FR-01 Ricerca unica:** una casella, risultati misti da tutti i pack
  installati, filtro per area/lingua/tipo, sinonimi IT/EN
  (es. “tubo che perde” / “leaking pipe” trovano la stessa guida).
- **FR-02 Ranking pratico:** guide passo-passo prima dell'enciclopedia per
  domande “come faccio…”; ogni risultato dichiara tipo, fonte, lingua,
  data del contenuto.
- **FR-03 Lettura:** tipografia leggibile, immagini, indice, stampa/PDF,
  modalità scura, dimensione testo regolabile, funziona da tastiera.
- **FR-04 Navigazione per aree:** Casa, Salute, Cucina, Bambini/Scuola,
  Outdoor/Mappe, Dizionario, Giochi, Vault personale.
- **FR-05 Mappe offline:** scelta regione prima del download, ricerca luogo
  offline, attribuzione OpenStreetMap sempre visibile.
- **FR-06 Vault personale:** aggiungi file locali, indicizzazione testo/PDF,
  esclusione dal backup condiviso, avviso chiaro: resta sul dispositivo.
- **FR-07 Pack manager:** elenco pack con dimensione, versione, data,
  licenza; installa/rimuovi/aggiorna singolo pack; spazio libero verificato
  prima di iniziare.
- **FR-08 USB:** procedura guidata “copia su USB”, verifica checksum,
  avvio dalla USB su altro computer della stessa casa.
- **FR-09 Rete domestica:** pulsante “Condividi in casa” con indirizzo/QR
  locale, spegnimento esplicito, nessun accesso da internet.
- **FR-10 Giochi:** pack giochi HiddenBytes giocabili offline, splash e
  identità coerenti con Worlds, nessun link esterno attivo offline.
- **FR-11 Aggiornamenti:** controllo versione solo quando online e su
  richiesta; mai telemetria obbligatoria; edizione posseduta resta usabile
  per sempre anche se il sito chiude.
- **FR-12 Supporto:** guida rapida offline IT/EN, diagnostica in un clic
  (versione, pack, spazio, checksum) da incollare in email di supporto.

## 6. Requisiti sui contenuti

- **CR-01 Provenienza:** ogni documento ha fonte, autore/editore, licenza,
  data snapshot e URL originale nel manifesto del pack.
- **CR-02 Solo licenze libere nel Core:** pubblico dominio, CC0, CC BY,
  CC BY-SA, ODbL (mappe) o contenuti originali rilasciati con licenza libera.
  Contenuti CC BY-NC* (iFixit, Khan Academy…) **esclusi dal Core e dai pack
  ufficiali**: anche se non vendiamo, un pack NC non è ridistribuibile
  liberamente da chi lo riceve e rompe la promessa open source. Eventuali
  pack NC solo come aggiunte separate, chiaramente marcate, mai predefinite.
- **CR-03 Attribuzione visibile:** crediti su documento e pagina Fonti;
  per Stack Exchange: sito d'origine, link domanda, nomi autori e link
  profili, come richiesto dalla loro attribuzione CC BY-SA.
- **CR-04 Share-alike rispettato:** adattamenti CC BY-SA restano CC BY-SA;
  separare nettamente contenuti liberi, guide originali e software.
- **CR-05 Selezione, non accumulo:** tetto dimensione per pack; entra solo
  ciò che risponde a domande reali misurate (lista domande di prova §10).
- **CR-06 Salute:** solo informazioni generali, disclaimer su ogni guida,
  numeri emergenza per paese, revisione delle guide critiche prima del lancio.
- **CR-07 Lingue:** interfaccia e guide originali IT/EN complete; contenuti
  terzi dichiarati per lingua, mai traduzioni automatiche spacciate per
  revisionate.
- **CR-08 Freschezza:** data snapshot su ogni pack; contenuti datati
  (norme, prezzi, orari) esclusi o marcati come storici.

Fonti candidate da auditare (nessuna approvata finché licenza e dimensione
non sono verificate): Wikipedia IT/EN e Simple English, Wikibooks/Wikijunior,
Wiktionary, Appropedia, Stack Exchange selezionati (DIY, Cooking, Gardening,
Bicycles, Parenting…), Project Gutenberg, OpenStreetMap, manuali pubblici
con licenza esplicita.

Nota tecnica da verificare nello spike: Kiwix/ZIM è lo standard esistente per
Wikipedia offline e il software è GPL-3.0; riuso, fork o semplice
interoperabilità hanno conseguenze diverse su licenza del nostro codice.
Alternativa: reader proprio con indice full-text locale (es. SQLite FTS5) e
pack compressi. La scelta è un gate, non un dettaglio.

### Audit fonti v0.1 — esito (1 gennaio 2027)

Documento separato: `audit-fonti-libreria-offline-v0.1.md`. In sintesi:
Wikipedia IT mini ~3,3 GB e Simple English maxi ~2,9 GB non stanno insieme
nel Core; Cooking SE ~0,24 GB sì, DIY ~2 GB solo come sottoinsieme curato
o pack opzionale; mappe solo come estratto regionale (OSM Italia/UK grezzi
~2,1–2,2 GB, sotto-regioni 207–600 MB); iFixit/Khan esclusi (NC).
Budget Core obiettivo 1,2–3,0 GB con guide originali, selezioni IT/EN,
salute di base, Q&A curate, dizionario sottoinsieme, una mappa regionale,
giochi e reader.

## 7. Requisiti non funzionali

- **NFR-01 Offline vero:** zero richieste di rete in lettura; test con
  Wi-Fi spento e monitoraggio traffico.
- **NFR-02 Leggerezza:** Core ≤4 GB; installazione senza raddoppio spazio;
  avvio <3 s e ricerca <1 s su laptop datato con disco meccanico/USB.
- **NFR-03 Piattaforme:** Windows e Mac V1; Linux se costo marginale;
  telefono via rete domestica, non come archivio principale.
- **NFR-04 Privacy:** nessun account, nessuna telemetria di lettura,
  Vault solo locale, condivisione domestica opt-in e visibile.
- **NFR-05 Sicurezza:** pacchetti firmati/checksum, niente esecuzione di
  codice dai contenuti, server locale legato alla rete di casa.
- **NFR-06 Accessibilità:** contrasto, focus tastiera, testo ridimensionabile,
  linguaggio semplice nelle guide.
- **NFR-07 Modularità:** codice in moduli con responsabilità singola
  (reader, ricerca, pack manager, mappe, vault, condivisione, build
  contenuti) e documentazione consistente aggiornata nella stessa passata,
  secondo la regola già nel Knowledge Graph.
- **NFR-08 Reversibilità:** disinstallazione = cancella cartella; i file
  dell'utente nel Vault non vengono mai cancellati senza conferma esplicita.
- **NFR-09 Open source verificabile:** repo pubblico, build riproducibile
  documentata, nessuna funzione presente solo in build chiuse; badge
  versione + commit visibili nel prodotto.

## 8. Modello: gratis e open source

- **Prezzo: zero. Per sempre.** Niente paywall, abbonamento, account, DRM,
  funzioni premium o pack a pagamento.
- **Codice open source** in repo pubblico: licenza da decidere (D4) tra
  MIT/Apache-2.0 (reader proprio) o GPL-3.0 (se riuso/fork Kiwix lo impone).
- **Guide originali** rilasciate con licenza libera (proposta: CC BY-SA 4.0),
  così chiunque può tradurle e migliorarle.
- **Pipeline contenuti aperta:** script di selezione/build dei pack,
  manifesto fonti/licenze e criteri di inclusione nel repo; chiunque può
  ricostruire i pack o farne varianti (altra lingua, altra regione).
- **Distribuzione gratuita:** release GitHub + mirror economici
  (es. Internet Archive / torrent per i pack grandi) per non dipendere da
  hosting a pagamento; checksum firmati per ogni pack.
- **Sostenibilità senza vendita:** costi vivi = dominio/hosting leggero e
  tempo di manutenzione. Supporto volontario Ko-fi HiddenBytes già esistente,
  dichiarato facoltativo e senza contropartite funzionali.
- **Contributi:** guide, traduzioni, correzioni e pack regionali via repo,
  con revisione e attribuzione ai contributori.
- **Governance leggera:** maintainer Daniele/Anacleto, issue pubbliche,
  roadmap e residuali dichiarati secondo modus operandi.

## 9. Distribuzione e lancio

- Pagina progetto su dominio HiddenBytes (sottodominio da decidere) +
  repo pubblico, IT/EN, download gratuito, video Wi-Fi spento con domande reali.
- HiddenBytes Daily: reel “nemico = internet giù, numero = GB/domande,
  verdetto” solo quando demo reale esiste; niente promesse non misurate.
- Worlds: scheda prodotto distinto dai giochi Family; pack giochi come ponte.
- Comment-to-DM per il link gratuito; Ko-fi supporter facoltativo e separato,
  mai presentato come prezzo o sblocco.

## 10. Gate di accettazione

1. **Gate domande reali:** 50 domande casa/famiglia IT+EN (ustione, tubo,
   pane senza forno, febbre, compiti, mappa zona…): ≥90% con risposta utile
   nel primo risultato o nei primi tre, misurato a Wi-Fi spento.
2. **Gate installazione:** utente non tecnico installa Core e trova una
   risposta senza aiuto, su Windows e Mac puliti; tempo e intoppi registrati.
3. **Gate licenze:** manifesto completo, zero contenuti NC in Core e pack
   ufficiali, attribuzioni verificate a campione e da script, licenze
   codice/guide dichiarate nel repo.
4. **Gate dimensione/prestazioni:** Core ≤4 GB, ricerca <1 s, avvio <3 s
   su hardware datato dichiarato.
5. **Gate privacy/offline:** zero traffico in lettura, Vault mai in rete,
   condivisione domestica spenta di default.
6. **Gate sostenibilità:** download e aggiornamenti reggono su canali
   gratuiti/economici (release, mirror, torrent) senza costi vivi rilevanti;
   manutenzione compatibile col tempo disponibile.
7. **Gate Daniele:** prova su iPhone (rete domestica) e computer, badge
   versione visibile, residuali dichiarati prima di qualsiasi lancio.

**Kill criteria:** licenze non pulite; Core non sta in 4 GB con risposte
utili; installazione richiede assistenza; hosting/manutenzione non sostenibili
gratis; nessun interesse misurabile per il Core gratuito.

## 11. Rischi principali

| Rischio | Mitigazione nel requisito |
|---|---|
| “È gratis online” | è gratis anche da noi: valore = selezione bilingue/guide/ricerca/pack leggeri, codice aperto |
| Licenze NC / attribuzione incompleta | CR-01…04, manifesto, script di verifica |
| Contenuti medici pericolosi/datati | disclaimer, revisione, esclusione consigli specifici |
| Download pesante/costoso da ospitare | pack modulari, Core ≤4 GB, release/mirror/torrent §8 |
| Supporto Windows/Mac infinito | diagnostica un clic, hardware minimo, issue pubbliche, niente promesse commerciali |
| Copia percepita del riferimento | nome/identità/guide/selezione originali, bilingue |
| Marchio/nome già usato | ricerca marchio e dominio prima di annunciare |

## 12. Decisioni aperte per Daniele

- **D1 Posizionamento — APPROVATA da Daniele 1 gennaio 2027:** bilingue
  IT/EN casa/famiglia, Core leggero gratis e open source.
- **D2 Nome:** 3–5 candidati originali + verifica dominio/marchio/handle.
- **D3 Piattaforme V1:** Windows+Mac (+ telefono via rete domestica)
  raccomandato; Linux sì/no.
- **D4 Licenze open source:** codice MIT/Apache-2.0 vs GPL-3.0 (dipende da D8);
  guide originali CC BY-SA 4.0 proposto.
- **D5 Vault personale e pack giochi:** dentro V1 (differenziatori) o dopo?
- **D6 Distribuzione pack:** release GitHub + mirror/torrent; niente USB vendute.
- **D7 Rapporto con HiddenBytes:** prodotto HiddenBytes o marchio separato?
- **D8 Tecnologia reader:** spike Kiwix/ZIM vs reader proprio, con licenze.

## 13. Prossimo passo proposto

D1 approvata e audit fonti v0.1 fatto (1 gennaio 2027): Core ≤4 GB solo
con selezione curata e pipeline propria, ZIM interi come pack opzionali.
Prossimo: spike tecnico reader + pack campione + mappa regione → mockup
giudicabile → MVP Core gratuito → gate domande reali → pubblicazione
gratuita. Nessun lancio prima dei gate licenze, installazione e offline.

---
Fonti: post e profilo Instagram segnalati; pagina prodotto del riferimento
(verificata 1 gennaio 2027); regole di attribuzione Stack Exchange CC BY-SA;
licenza OpenStreetMap ODbL e attribuzione; Kiwix/ZIM GPL-3.0 da verificare
nello spike. Questo documento è una bozza di requisiti, non un parere legale.
