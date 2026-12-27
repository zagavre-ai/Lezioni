# Figura 38 — controllo

**File:** `fig38.svg` — viewBox 0 0 611 321 (dimensioni intere dell'originale, didascalie comprese). Nessun `<image>`, scritte vere `<text>` Figtree.

## Metodo
Strumento semi-automatico `w3/tool` (build.py + cfg/fig38.py): riempimenti azzurri = poligoni (contorno levigato con gaussiana 0,9–1,8 px, tacche riprese per differenza e riaggiunte, filo grigio #8a8a8a 0,6 px, niente linee grigie entro 2,5 px dal riempimento); linee grigie = tracciati dello scheletro con spessore calibrato sull'inchiostro (colore #5a5a5a); tratteggi rossi #ed5d66 come segmenti/dasharray; puntini = cerchi; scritte = `<text>` posizionati sul riquadro d'inchiostro dell'originale. Dettagli: tratteggio rosso rifatto a mano (2 segmenti con stroke-dasharray, spessore 1,15, passo 4,1 px misurato sull'originale); bordo superiore sinistro (lato di cucitura) rifatto come polilinea retta + piccola tacca; tacca del davanti-scollo ammorbidita.

## Misure compare.py (4×, scritte escluse)
media 0.28 px · p95 0.71 · p99 1.06 · max 1.8 · % > 1,5 px: 0.07 · % > 2 px: 0.0 · rapporto inchiostro 0.99
Obiettivo (p99 ≤ 1,5; % > 2 px < 0,5): raggiunto.

## Scritte (testo esatto, tipo, dimensione)
CP3 (r, bianco, 10,16 px); Dietro (r, bianco, 10,69 px); «Mappa del dietro della mantella» (r, grigio #767175, 14,12 px); «Sagoma del dietro della mantella» (r, grigio, 14,08 px)

## Difetti
- Trovati e corretti: spuri/zigzag grigi lungo i tratteggi rossi; alone bianco tra riempimento e filo; contorni a scalini del riempimento; frammenti di linea attorno alle etichette azzurre; puntini mancanti.
- Residui noti (minori): le tacche sul bordo delle sagome sono riprese ma più «tonde» dell'originale; piccolo uncino di 1 px all'angolo del tratto grigio (angolo in alto a destra / spigolo del tratto superiore); il filo grigio dell'originale è più chiaro (#8a–#b0) del grigio calibrato sull'inchiostro (#5a5a5a, più scuro ma più sottile); angoli del riempimento leggermente arrotondati (< 1 px).

## Avvertenze
- Il carattere delle scritte originali è un «slab serif» (macchina da scrivere); come da consegna le scritte sono in Figtree: lettere identiche, forma diversa.
- Il controllo finale va fatto da una sessione diversa da chi ha disegnato.

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Scarti: media 0,22, p95 0,56, p99 1,03, max 1,68, 0,03% oltre 1,5 px, 0% oltre 2 px. Scritte verificate parola per parola. Difetto trovato (frammento orizzontale spurio in alto a destra della mappa) corretto. Residui: curve a segmenti (non Bézier), gradini <0,5 px sul bordo superiore, tacche più nette dell'originale.
