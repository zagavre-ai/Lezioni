# Supporto A · Laboratori 12 · stato (27/12/2026)

Figure assegnate: 4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16.

## Fatte e pubblicate (SVG + controllo misurato)
4, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16. Nessun `<image>`, scritte vere `<text>` Figtree (incorporato), viewBox = dimensioni intere dell'originale (la 12 include l'elenco di 11 punti).

## Controllo separato (3 agenti) e correzioni
- Primo controllo separato su tutte le figure. Corretti dopo: 4 (griglia e figurino), 7 (pince, filo H5), 8/9/10 (DF, tratteggio rosso regolare, frammenti), 11 (spessore, alone, alamari, sagoma), 13 (figurino e griglia rifatti), 15 (tratteggio, tacche).
- **Un secondo controllo separato dopo le correzioni NON è stato fatto** su 4, 7, 8, 9, 10, 11, 13, 15. Le misure dopo le correzioni sono dei disegnatori (cmp.py, p99 vedi `figN_controllo.md`). 6, 12 e 16 non hanno richiesto correzioni dopo il controllo (difetti solo lievi).

## Difetti residui (dettaglio in `figN_controllo.md`)
- Scritte: Figtree sans al posto del serif dell'originale; in molte figure il corpo è ~11 px nel viewBox, cioè ~18–22 px a 1080p (sotto 22 in 8, 9, 10, 15: è la dimensione dell'originale, non ingrandita).
- Rosso più saturo/netto dell'originale sfumato (8, 9, 10, 15).
- 4 e 13: dita della mano destra e piedi schematici; nero del figurino approssimato dove si incrocia col rosso; 13: 0,55% dei pixel oltre 2 px.
- 11: alamari semplificati, tratteggio di orli/polsi reso continuo.
- 12: bordi con piccoli scalini (dal bitmap), filetto grigio più marcato.
- 15: filo grigio sottile attorno alla sagoma azzurra (l'originale ha bordo morbido).
- 16: due rattoppi a mano (ridge); rilanciando vec.py si perdono.

## Strumenti
Gli script di rifinitura (cfgN.py, postN.py, ridge.py, geo.py…) sono rimasti nella scratchpad della sessione e non sono nel repository.
