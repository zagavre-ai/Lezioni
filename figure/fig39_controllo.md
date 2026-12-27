# Figura 39 — controllo

**File:** `fig39.svg` — viewBox 0 0 610 321 (dimensioni intere dell'originale, didascalie comprese). Nessun `<image>`, scritte vere `<text>` Figtree.

## Metodo
Strumento semi-automatico `w3/tool` (build.py + cfg/fig39.py): riempimenti azzurri = poligoni (contorno levigato con gaussiana 0,9–1,8 px, tacche riprese per differenza e riaggiunte, filo grigio #8a8a8a 0,6 px, niente linee grigie entro 2,5 px dal riempimento); linee grigie = tracciati dello scheletro con spessore calibrato sull'inchiostro (colore #5a5a5a); tratteggi rossi #ed5d66 come segmenti/dasharray; puntini = cerchi; scritte = `<text>` posizionati sul riquadro d'inchiostro dell'originale. Dettagli: tratteggio rosso rifatto a mano (polilinea + dasharray); tratto rettilineo del bordo superiore (x 198–233) rifatto come retta.

## Misure compare.py (4×, scritte escluse)
media 0.21 px · p95 0.5 · p99 0.9 · max 1.68 · % > 1,5 px: 0.02 · % > 2 px: 0.0 · rapporto inchiostro 1.0
Obiettivo (p99 ≤ 1,5; % > 2 px < 0,5): raggiunto.

## Scritte (testo esatto, tipo, dimensione)
CP3 (r, bianco, 10,03 px); Davanti (r, bianco, 11,04 px); «Mappa del davanti della mantella» (r, grigio #767175, 14,19 px); «Sagoma del davanti della mantella» (r, grigio, 14,17 px)

## Difetti
- Trovati e corretti: spuri/zigzag grigi lungo i tratteggi rossi; alone bianco tra riempimento e filo; contorni a scalini del riempimento; frammenti di linea attorno alle etichette azzurre; puntini mancanti.
- Residui noti (minori): le tacche sul bordo delle sagome sono riprese ma più «tonde» dell'originale; piccolo uncino di 1 px all'angolo del tratto grigio (angolo in alto a destra / spigolo del tratto superiore); il filo grigio dell'originale è più chiaro (#8a–#b0) del grigio calibrato sull'inchiostro (#5a5a5a, più scuro ma più sottile); angoli del riempimento leggermente arrotondati (< 1 px).

## Avvertenze
- Il carattere delle scritte originali è un «slab serif» (macchina da scrivere); come da consegna le scritte sono in Figtree: lettere identiche, forma diversa.
- Il controllo finale va fatto da una sessione diversa da chi ha disegnato.

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Scritte verificate parola per parola, tratteggi, tacche e puntini presenti, nessuna macchia. Residui non bloccanti: curve a segmenti (non Bézier), angoli un po' smussati, un uncino di circa 1 px, azzurro circa 2% più esteso dell'originale.
