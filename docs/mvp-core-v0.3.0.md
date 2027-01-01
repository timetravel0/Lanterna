# Lanterna MVP Core v0.3.0 — report
**Data:** 1 gennaio 2027 · Mockup v0.2.0 approvato da Daniele

## Costruito e misurato

- 132 documenti: 36 guide originali IT/EN (CC BY-SA 4.0), 44 introduzioni
  Wikipedia IT, 28 Simple English, 24 Q&A Cooking Stack Exchange con
  attribuzione autore/link per ogni risposta.
- Pipeline aperta `pipeline.py`: API ufficiali Wikimedia/Stack Exchange,
  cache locale, fallback se un'API è giù; chiunque può ricostruire il pack.
- Pack Core SQLite FTS5: 323.584 byte; manifesto con checksum, zero NC.
- Gate 50 domande reali IT/EN: **50/50 nei primi 3**, media 3 ms/query.
- Test automatici 3/3; badge v0.3.0-mvp; splash HiddenBytes.

## Residuali dichiarati

Selezione ancora piccola (introduzioni, non voci intere); mappa regionale
OSM, vault, pack manager, rete domestica, copia USB, build Windows/Mac e
installazione utente non tecnico non ancora provati. Nome Lanterna da
verificare (marchio/dominio/handle). Giudizio iPhone/computer di Daniele
con badge v0.3.0-mvp è il prossimo gate.
