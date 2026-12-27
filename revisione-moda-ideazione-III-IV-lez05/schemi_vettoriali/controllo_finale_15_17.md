# Controllo finale image15 / image16 / image17 (controllore indipendente)

Render: Chromium a dimensione piena (viewBox = pixel del raster) in `ctlF/r15.png r16.png r17.png`. Dimensioni identiche agli originali (verificato).
Misure: inchiostro = luminanza < 110. «Orig→SVG» = % pixel d'inchiostro dell'originale che hanno inchiostro SVG entro 2/4/8 px; «SVG→Orig» = il viceversa. Colore: scarto medio |R−O| per canale dopo sfocatura 8 px (zona intera) e dE euclideo RGB medio sui pixel non-sfondo comuni (non è CIEDE: è RGB).
`grep -c "<image|base64"` = **0** su image15, image16, image17 (OK, controllo completato).

## Inchiostro (%)
| zona | px inch. orig | px inch. SVG | Orig→SVG 2/4/8 px | SVG→Orig 2/4/8 px |
|---|---|---|---|---|
| 17 figura 1 | 28073 | 56812 | 69.1 / 77.7 / 88.9 | 38.8 / 47.2 / 59.6 |
| 17 figura 2 | 35121 | 52368 | 56.0 / 66.7 / 81.3 | 37.9 / 43.3 / 53.4 |
| 17 cilindro alto | 12309 | 13547 | 83.0 / 93.6 / 99.9 | 90.8 / 98.4 / 100 |
| 17 figura 4 (x≥2680) | 23296 | 14044 | 50.6 / 69.2 / 88.1 | 61.1 / 69.1 / 79.9 |
| 17 cilindro basso (x2200-2680,y360-720) | 4093 | 5112 | 66.1 / 80.4 / 94.4 | 52.5 / 57.6 / 80.8 |
| 15 Dis. 2 (x<1700) | 24248 | 30941 | 66.4 / 80.0 / 89.0 | 65.0 / 79.1 / 91.7 |
| 15 Dis. 3 (x≥1700) | 37032 | 36059 | 57.3 / 72.3 / 87.4 | 62.3 / 76.7 / 88.9 |
| 16 intera | 68698 | 75464 | 84.0 / 90.9 / 94.9 | 79.7 / 89.5 / 94.4 |

## Colore (zona intera, scarto medio per canale R,G,B ; scarto con segno SVG−orig)
| zona | |Δ| R,G,B | Δ con segno | dE RGB medio su non-sfondo comune |
|---|---|---|---|
| 17 fig1 | 9.3 / 11.8 / 12.9 | +0.2 / −1.7 / −2.7 | 62.9 (media orig 217,207,201 · SVG 234,223,215) |
| 17 fig2 | 14.3 / 15.8 / 17.9 | +3.9 / +4.1 / +2.0 | 83.7 (201,192,183 · 227,220,207) |
| 17 cil. alto | 11.8 / 11.1 / 10.8 | +9.6 / +8.3 / +7.7 | 36.3 (213,208,205 · 233,228,222) |
| 17 cil. basso | 16.0 / 17.2 / 16.5 | +15.2 / +13.4 / +13.1 | 53.9 (215,202,197 · 235,225,217) |
| 17 fig4 | 11.1 / 11.4 / 11.7 | +7.8 / +5.8 / +2.0 | 52.5 (209,195,182 · 231,218,198) |
| 15 Dis. 2 | 3.6 / 4.0 / 4.6 | −0.4 / +0.1 / +0.4 | 33.6 |
| 15 Dis. 3 | 7.6 / 9.1 / 12.2 | +0.4 / +2.1 / +2.3 | 43.8 |
| 16 | 2.8 / 3.0 / 3.8 | −0.1 / +0.3 / +1.1 | 33.5 |
Sfondo angolo: img17 orig 227.6/227.5/227.3, SVG 226/226/224 (−1.6/−1.5/−3.2); img15 orig 253.8/253.1/253.4, SVG 254; img16 orig 254.4, SVG 255.

## Scritte
| scritta | orig (bbox, corpo glifi) | SVG | scarto |
|---|---|---|---|
| Dis. 2 (img15) | x152–234, y1151–1174, w83 h24 | x153–237, y1147–1173, w85 h27 | pos ≤+3/−4 px; corpo +3 px in altezza (+12%) |
| Dis. 3 (img15) | x3217–3300, y1180–1204, w84 h25 | x3218–3302, y1177–1203, w85 h27 | pos ≤+3 px; corpo +2 px |
| Dis. 4 (img16) | x1932–2062, y1576–1614, w131 h39 | x1933–2063, y1576–1613, w131 h38 | ≤1 px: **OK** |
Dis. 2 e Dis. 3 leggermente più alte (+2/+3 px su ~25: font-size 38 un po' grande, ≈ 35 sarebbe giusto); nessuna è fuori posto oltre 4 px. Font Figtree vs carattere originale (sans simile): non verificata la forma dei glifi a 4×.

## Estensione (bbox non-sfondo, SVG−orig, px)
fig1: alto −15, basso +22 (SVG sale 15 px più su; i piedi arrivano al bordo 1311 vs 1289). fig2: alto −34, destra −3, basso +4. cil. alto: destra −12, basso −21. fig4: alto −16, basso +22. Dis.2: alto +6. Dis.3: alto −5, destra −2. img16: ≤3 px.

## Difetti principali per zona (stima da confronto visivo a piena risoluzione ridotta + metriche; NON ho fatto il confronto a 4× di tutta la figura)
**image17 – il peggiore, non passa i criteri rette 1,5 px / curve 2 px.**
- Fig. 1: ricall inchiostro 2 px solo 69%, precisione 39% → l'SVG ha il doppio di inchiostro (56.8k vs 28.1k px): pieghe/linee nere troppo fitte e spesse. Testa SVG ~15 px più in alto; viso con labbra/guancia disegnate, originale a viso vuoto; giunti dei gomiti/polso come toppe rettangolari rosa assenti nell'originale; perline rosse sul lato sinistro più grandi e sature (area ~+40 px di larghezza). Tessuto più chiaro di ~17/16/14 livelli RGB.
- Fig. 2: peggior zona (recall 56%, precisione 38%, dE 83.7): scarto colore 14-18/canale; striscia verde troppo larga/satura (≈ +30 px di larghezza) e orlo inferiore con lembo rosa non presente; mano sinistra a dita divaricate disegnate diverse (dita tubolari); testa −34 px più alta, capelli diversi. Gonna più chiara di ~26 livelli.
- Cilindro alto: forma buona (recall 98% a 4 px), ma interno più chiaro di ~9 livelli, base 21 px più corta, bordo greca 12 px più stretto a destra; greca non identica (larghezza bordo).
- Cilindro basso: SVG più chiaro di ~14 livelli, ellisse superiore più larga/visibile; recall 80% a 4 px, precisione solo 58%: contorni in più.
- Fig. 4: braccia grosse tubolari (originale: bracci snodati sottili) → inchiostro 14.0k vs 23.3k, recall 51% a 2 px; la gonna finisce ~y1190 con orlo greca in basso e figura 22 px più lunga; testa 16 px più alta; gonna più chiara +22 livelli, capelli castano chiaro vs castano scuro/ricci dell'originale.
**image15** – discreto. Dis. 2: recall/precisione 80/79% a 4 px, colore quasi pari (|Δ|≈4); pieghe del vestito diverse (più verticali, più scure nel corpo), capelli grigi a spirale più contrastati e meno sottili, chignon/orecchino nero in più (~15 px). Dis. 3: recall 72% a 4 px, colore |Δ| fino a 12 (B); celle peggiori: x3000 y600-800 (orig più chiara di ~27-38 livelli: gonna/panneggio a destra) e x2400 y800 (orig più scura di 18-32: ombra del vestito centrale); cilindro con ellisse superiore più grande e marcata; ganci in cima più grigi e più lunghi.
**image16** – migliore (recall 91% a 4 px; precisione 90%; |Δ|≈3). Difetti: capelli a spirale diversi (orig ricci a trecce, SVG nero con trama bianca a punti; ≈ cella x1000 y0 err 38: SVG più scuro di 19), maniche con striature verticali verdi vs bordi lisci dell'originale (cella x800-1400 y200 err 27-32), orlo inferiore con lembo a onde diverso (~15 px).

## Verdetto onesto
- Criterio CLAUDE.md §8 (rette 1,5 px, curve 2 px, a 4×): **non rispettato** per image17 (recall a 2 px 50-83%); image15 e image16 vicine ma non entro 2 px su tutte le linee (57-84% a 2 px, 87-95% a 8 px).
- Colore: image16 e image15 Dis. 2 entro ~4 livelli; image17 tutte le zone più chiare di 10-26 livelli sul tessuto.
- Scritte: Dis. 4 OK; Dis. 2 e 3 corpo +2/+3 px.
- Non completato: confronto a 4× ritaglio per ritaglio di tutta la figura; CIEDE2000; verifica dei glifi delle scritte oltre bbox. Nessun «OK» per questi.
