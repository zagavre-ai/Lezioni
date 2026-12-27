# Ridisegno a mano in vettoriale delle tavole del libro (lezione «Lavorazione»)
Sorgenti raster: /home/user/work/img2/pNN.png (NN = numero pagina del PDF). Guardale con Read (puoi ritagliare/ingrandire con PIL per leggere i dettagli).
Per ogni tavola assegnata scrivi /home/user/work/svg/pNN.svg a mano (niente potrace, niente tracciamento automatico, niente OCR come testo finale):
- viewBox con le stesse proporzioni dell'immagine sorgente (larghezza 1600 unità, altezza proporzionale).
- Linee vere: <line>, <rect>, <path> con curve; spessori e colori come nell'originale (arancio intestazioni ~#ED7D31, celeste sagome ~#00B0F0, crema/pesca celle intestazione, grigio bordi, rosso tratteggiato dove c'è). Schizzi dei capi: ridisegna i contorni con path puliti (cuciture, orli, spacchi, frecce, tratti punteggiati).
- Testo vero: <text font-family="Figtree, sans-serif"> con le stesse parole dell'originale, stessa posizione e grandezza, grassetto dove è grassetto. Le scritte sono quelle della prof: se nella sorgente c'è un refuso lo si CORREGGE (ortografia, accenti, nomi propri) e lo elenchi; numeri e misure restano come sono. Leggi bene ogni parola ingrandendo il ritaglio. Nessuna scritta saltata.
- Mai tagliare nulla: tutta la tavola, con piccolo margine. Niente immagini raster incorporate.
- Controlla il tuo lavoro: renderizza con python3 /home/user/work/vec/rsvg.py pNN.svg out.png 1 (chromium) e confrontalo con l'originale affiancato; correggi finché linee e scritte coincidono (rette entro ~1,5 px, curve entro ~2 px a 1600 di larghezza).
- Se una tavola è troppo fitta (decine di schizzi minuscoli), disegna comunque tutti gli schizzi in forma semplificata ma fedele nella posizione e nel contorno principale, e dichiaralo.
Alla fine scrivi /home/user/work/svg/log_<tuo_nome>.md: per ogni pagina, refusi corretti, scritte dubbie, schizzi semplificati, difetti residui. Non toccare altri file.
