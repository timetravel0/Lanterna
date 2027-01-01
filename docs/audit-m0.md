# Audit M0 · 1 gennaio 2027 · v0.9.0

Clone pulito di master 68362f5 dopo il confronto delle fonti. Linux, Python 3.12. Gate parziale.

- python tools/setup_all.py --light si interrompe dopo 84,506 s senza libzim ma lascia core.db. Dopo pip install libzim, ripetizione nella stessa cartella con cache presente in 93,032 s fino all'errore HTTP 503 di Overpass. Anche python tools/build_map.py fallisce in 8,447 s con 503. Mappa assente.
- Core 220 documenti, SQLite 679936 byte, sample.zim 78962 byte, manifesto 34443 byte. L'archivio ZIM campione usa solo DOCUMENTS, non l'intero Core.
- make_server su loopback, /health.json v0.9.0 ok. Test HTTP con socket.connect Python limitato a 127.0.0.1, non isolamento hardware. Prime dieci domande di tools/run_gate.py in ordine, verifica titolo nel corpo HTML e ID atteso nei primi tre di search_all. 10/10, tempi HTTP in ms 22,9 / 2,1 / 1,5 / 1,4 / 1,3 / 1,4 / 1,4 / 1,1 / 1,4 / 1,2. Nessun giudizio sulla qualità editoriale.
- python tools/export_usb.py /tmp/usb in 0,040 s e python tools/verify_usb.py /tmp/usb/Lanterna. 47 file nel manifesto, 843508 byte, zero corrotti. Cartella temporanea senza mappa, nessuna prova exFAT o dispositivo fisico.

## Residuali da risolvere

M1 deve controllare il manifesto e distinguere il Core pronto da mappa e pack ancora da recuperare. La sola presenza del database e lo stato HTTP ok non bastano. Verificare le dipendenze prima dei download. La pipeline non riprende la cache se tutte le fonti falliscono. M2 deve includere libzim. M4 richiede retry separato e fonti con disponibilità verificata. M7 deve distinguere integrità da completezza.

## STOP M1

[Mockup navigabile](../mockup/primo-avvio.html) separato dal prodotto. Il modulo di ricerca lascia il posto a un percorso iniziale in quattro schermate solo alla prima configurazione. Casa preselezionata per contenere il download. Stime dal catalogo per i soli extra. Chromium a 390 e 1280 px, quattro passaggi senza overflow orizzontale. Download, area, spazio, verifica e risposta sono dimostrativi. Nomi del catalogo ancora in italiano. Attesa approvazione layout prima del rebuild. Nessuna modifica al badge.
