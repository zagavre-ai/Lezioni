# Figura 40 — controllo

**File:** `fig40.svg` — viewBox 0 0 659 272 (dimensioni intere dell'originale, didascalie comprese). Nessun `<image>`, scritte vere `<text>` Figtree.

## Metodo
Strumento semi-automatico `w3/tool` (build.py + cfg/fig40.py): riempimenti azzurri = poligoni (contorno levigato con gaussiana 0,9–1,8 px, tacche riprese per differenza e riaggiunte, filo grigio #8a8a8a 0,6 px, niente linee grigie entro 2,5 px dal riempimento); linee grigie = tracciati dello scheletro con spessore calibrato sull'inchiostro (colore #5a5a5a); tratteggi rossi #ed5d66 come segmenti/dasharray; puntini = cerchi; scritte = `<text>` posizionati sul riquadro d'inchiostro dell'originale. Dettagli: 8 puntini neri (r 1,65) inseriti con coordinate misurate sui pixel; lato obliquo destro (C1–A2) rifatto come retta tra i due punti; etichette azzurre/grigie estratte per colore e ripulite dai residui con GKILL.

## Misure compare.py (4×, scritte escluse)
media 0.21 px · p95 0.5 · p99 0.75 · max 1.41 · % > 1,5 px: 0.0 · % > 2 px: 0.0 · rapporto inchiostro 1.0
Obiettivo (p99 ≤ 1,5; % > 2 px < 0,5): raggiunto.

## Scritte (testo esatto, tipo, dimensione)
Grigie #767275: D1 10,0; D 9,06; D2 9,84; A1 10,09; A 10,0 px. Azzurre #0abaee: D4 10,11; C 9,72; C1 10,13; D3 10,57; B 11,07; A2 10,93; B1 10,73; A3 10,86 px. Bianche: CP3 9,89; Colletto 10,22; DF (ruotato -90°) 10,57 px. Didascalie (grigio): «Tracciato del colletto» 13,8; «Sagoma del colletto» 13,59 px. Tutte Figtree Regular (400).

## Difetti
- Trovati e corretti: spuri/zigzag grigi lungo i tratteggi rossi; alone bianco tra riempimento e filo; contorni a scalini del riempimento; frammenti di linea attorno alle etichette azzurre (fig. 40); puntini mancanti (fig. 40).
- Residui noti (minori): le tacche sul bordo delle sagome sono riprese ma più «tonde» dell'originale; piccolo uncino di 1 px all'angolo del tratto grigio sotto il puntino A2; il filo grigio dell'originale è più chiaro (#8a–#b0) del grigio calibrato sull'inchiostro (#5a5a5a, più scuro ma più sottile); angoli del riempimento leggermente arrotondati (< 1 px).

## Avvertenze
- Il carattere delle scritte originali è un «slab serif» (macchina da scrivere); come da consegna le scritte sono in Figtree: lettere identiche, forma diversa.
- Il controllo finale va fatto da una sessione diversa da chi ha disegnato.

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Scritte verificate parola per parola, tratteggi, tacche e puntini presenti, nessuna macchia. Residui non bloccanti: curve a segmenti (non Bézier), angoli un po' smussati, un uncino di circa 1 px, azzurro circa 2% più esteso dell'originale.
