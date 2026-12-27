# fig43 — controllo (Laboratori 12, «Cappotti»)
File: /tmp/claude-0/s/121688252346/scratchpad/l12/w4/out/fig43.svg · viewBox 0 0 778 278 (intero, elenco compreso) · nessun `<image>`.

## Metodo
- Collo: contorno esterno = linea di livello 0,5 a sub-pixel di un campo morbido (255−min canale)/150, filtrato σ 1,0 a 4×, riempito col colore della banda misurato (mediana 9,158,224 → #099ee0) e bordo #24506e 0,8 px; contorno interno = linea di livello 0,5 della maschera del riempimento azzurro chiaro (158,218,246 → #9edaf6) dilatata di 2 px, con bordo #24506e 0,8 px. Le due tacche/tacchette sul perimetro sono quindi parte del contorno esterno.
- Segni «centro dietro» (linea blu notte con piedino) = due tracciati manuali (x 193,5 e 577,5, misurati).
- Titolo arancio (#ef7d25) e righe di testo (#333333) = `<text>` Figtree sul riquadro d'inchiostro misurato; punti elenco = cerchi arancio r 2,4 centrati (6,5; 225,5/240,5/255,5).

## Misure compare.py (4×, scritte escluse)
media 0,29 · p95 0,50 · p99 1,40 · max 9,71 · %>1,5 px 0,90 · %>2 px 0,76 · inchiostro 1,00.
Obiettivo p99 ≤ 1,5 raggiunto; **%>2 px = 0,76 (> 0,5)**: non raggiunto. Il residuo è concentrato nelle tacche sottili del perimetro (larghe ≈1 px nell'originale, rese approssimate) e in un punto del bordo sinistro (x 22–29, y 98–106, max 9,7 px su ≈20 pixel di contorno, tacca/frangia JPEG).

## Scritte
1. «SAGOME DEL COLLETTO DELLA MANTELLA» · 800 · 14,29 px · #ef7d25
2. «Si ricopiano le sagome del sottocolletto e del sopracolletto.» · 400 · 14,38 · #333333
3. «Si aggiunge 1 cm di cucitura lungo tutto il perimetro della sagoma del sottocolletto e del sopracolletto.» · 400 · 14,70
4. «Si riportano le due tacche del centro dietro, le due di attaccatura alla spalla della mantella e le due tacche prece-» · 400 · 14,90
5. «denti la rotondità.» · 400 · 14,88
(4–5: sillabazione come nell'originale, «prece-» a fine riga e «denti» a capo.)

## Difetti
- Corretti: banda troppo spessa e contorno a gradini (maschera binaria) → campo morbido a sub-pixel; titolo con contorno blu spurio (il campo morbido includeva il titolo arancio) → campo limitato alla zona delle sagome; bande arancio spurie intorno al titolo (tratti da componenti allungate) → NOCOL; testo scambiato per linee grigie (2405 tracciati) → nessuna linea grigia; esclusione delle discendenti nelle righe dal controllo.
- Residui: tacche del perimetro non perfettamente squadrate (≤1 px); lieve ondulazione del bordo (≤0,5 px) da rumore JPEG; le scritte dell'originale hanno grazie (Figtree qui); il segno del secondo colletto è più chiaro nell'originale (reso #1a3550, 0,9 px).

## Avvertenze
Font Figtree non incorporato. Il controllo %>2 px resta sopra l'obiettivo (0,76 contro <0,5), per via delle tacche sottili.

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Titolo e 3 voci dell'elenco presenti per intero (con «prece-/denti»); silhouette dei due colletti: media 0,25–0,6 px, max 1,35, 0% oltre 1,5 px; banda azzurra: media 0,81, p99 1,75; tutte e 6 le tacche e il segno del centro dietro presenti. Residuo non bloccante: bordo con ondulazione di circa 1 px; resta lo 0,76% di punti oltre 2 px (obiettivo <0,5%), dovuto alle tacche sottili del perimetro.
