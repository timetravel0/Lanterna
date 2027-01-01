# Chiavetta Lanterna completa — cosa manca e scelta granulare
> Stato storico v0.9.0. Per il collaudo attuale consultare [avanzamento](avanzamento.md).

**Data:** 1 gennaio 2027

## Scelta granulare (v0.9.0)

Ogni pack si sceglie singolarmente con dimensione stimata, area, lingua,
licenza e stato installato dichiarati prima del download:

- `python tools/choose_packs.py --list` catalogo completo
- `python tools/choose_packs.py` scelta interattiva per numeri
- `python tools/choose_packs.py --packs medicine-it,cooking-se`
- Preset: `leggera` (solo Core+mappa), `casa` ~602 MB,
  `famiglia` ~1,78 GB consigliata, `completa` ~4,69 GB
- Pagina `/packs` nella UI con stato e comando per ogni pack
- Conferma con stima MB e spazio libero prima di scaricare; checksum
  SHA-256 verificato a fine download; pack rimovibili/disabilitabili

## Cosa manca ancora per la chiavetta completa

1. **Eseguibili Windows/macOS** nella chiavetta (oggi script + Python;
   Linux provato): build CI da copiare in `.github/workflows/`, poi
   firma digitale per evitare avvisi SmartScreen/Gatekeeper.
2. **Primo avvio guidato**: wizard che chiede lingua, regione mappa,
   preset pack e vault, senza terminale.
3. **Aggiornamenti**: controllo nuove edizioni pack e nuova versione
   Lanterna quando c'è internet, con rollback; torrent/mirror per i
   pack grandi.
4. **Mappa della propria zona** scelta in wizard (oggi CLI), tile
   vettoriali e routing offline.
5. **Vault completo**: PDF/foto/OCR, backup cifrato opzionale su USB,
   mai incluso di default.
6. **Giochi HiddenBytes offline** e contenuti bambini/scuola più ampi.
7. **Guide DIY originali IT** (oggi DIY curato in inglese) e salute IT
   pratica ampliata.
8. **Accessibilità e famiglia**: testo grande, lettura vocale, profili
   bambino, stampa schede emergenza.
9. **Robustezza USB**: guida exFAT, verifica integrità periodica,
   copia di riserva, comportamento su chiavetta lenta/piena.
10. **Nome definitivo** verificato (marchio/dominio) e giudizio Daniele
    su iPhone/computer reale; pubblicazione release GitHub.

Repo e release restano solo strumenti: la chiavetta si riempie con
`setup_all.py` / `choose_packs.py` dalle fonti ufficiali.
