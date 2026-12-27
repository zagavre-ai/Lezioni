# Ripartenza · Mappe Laboratori 1-2 (Caputi), scadenza 28/12 ore 14

Stato (27/12 sera): mappe ridisegnate in vettoriale (`json/`), testi voci caricati su `voci-<tag>` (MAPPA_1..5, MAPPA_FINALE, RCP_MAPPE_PARTE1),
master avvisata con `stato.py --serve_master`. In attesa delle voci Kore in `scambio/<tag>/vox/NOME.wav`.

Quando le voci ci sono (Sara risveglia la chat):
1. `git -C <clone voci-<tag>> pull`; leggi `DALLA_MASTER.txt`; ascolta/trascrivi ogni voce (`trascrivi.py`), confronta con `voci/<tag>.json`.
2. `python3 scambio/mappe_caputi/monta_mappe.py L01 scene` (poi `parti`, poi `pdf`); stesso con `L02`.
   - scene: allinea la voce al testo (trascrizione), costruisce la mappa ramo per ramo, giallo sul riquadro letto, mappa intera ferma.
   - parti: rimette insieme la Parte dal ramo `revisione-<tag>`, taglia al fotogramma sul confine del pezzo (prima di P<n>, prima di T7, prima di VER),
     inserisce le scene e ricodifica (x264 veryfast CRF 19, AAC 192k, circa 6 minuti per Parte). Aggiorna timeline e vtt.
3. `scheda_da_timeline.py`, `sub_finale.py` (se serve), `controllo_rapido.py VIDEO "Titolo"` (serve `tesseract`: `apt-get install tesseract-ocr`), guardare il foglio.
4. `sha256sum` + `split -b 90M -d -a 2`, aggiornare RAPPORTO («Mappe inserite 27/12»), riconsegnare su `revisione-<tag>`, `stato.py --stato REVISIONATA`.
Ordine nelle Parti: lez01 P1: M1 prima di P1, M2 prima di P2, M3 prima di P4; P2: riepilogo prima di T7, M4 prima di P7, M5 prima di P9, finale prima di VER.
lez02 P1: M1 prima di P3, M2 prima di P5; P2: riepilogo prima di T7, M3 prima di P8, M4 prima di P9, M5 prima di P10, finale prima di VER.
