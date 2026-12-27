# Controllo figure «Cappotti» — controllo finale (controllore separato)

Non ho modificato nulla. Misure: SVG rasterizzato a 4× con Chromium (viewBox reale, per i ritagliati originale tagliato alla stessa altezza meno 1 px), contorno = bordo della maschera «non bianco» (min canale <225), distanza simmetrica originale↔disegno, in px dell'originale. Colonne: contorni del solo disegno (fuori dai riquadri dei testi): p95 / p99 / max, % punti >1,5 px, % >2 px. Numeri di tutte le 32 figure di `/home/user/w/b/fig/imageN.svg`.

| Fig | p95 | p99 | max | %>1,5 | %>2 | Scritte | Colori / tratto | Ritaglio |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.03 | 1.82 | 7.99 | 1.75 | 0.72 | 8 testi ok (Plat, titolo, DAVANTI, DIETRO, 4 righe «v.v. +6°»); titolo allargato con textLength | figurino: corpo nero spesso/sporco, rosso a macchie (orig. grigio sottile); ink 0,60 | ok |
| 6 | 0.75 | 1.0 | 6.01 | 0.27 | 0.21 | tutte le 26 lettere-punto + 4 scritte + CP1/v.v. +6°/DF: presenti | tratteggio rosso piu' saturo (#eb404c vs ~#ed5d66) | ok |
| 7 | 0.71 | 0.79 | 9.0 | 0.21 | 0.19 | tutte presenti (35 sigle + didascalie + «centro davanti DF») | rosso piu' saturo | ok |
| 9 | 0.56 | 0.75 | 4.6 | 0.08 | 0.07 | tutte presenti (6 DF, Para-montura, Listino sopratasca, Tasca, didascalie) | «DF» piu' piccolo dell'originale; rosso piu' saturo | ok |
| 10 | 0.56 | 0.75 | 2.15 | 0.02 | 0.01 | tutte le 16 sigle + CP1/v.v./Cappuccio/DF + didascalie | rosso/tratteggio piu' marcato | ok |
| 12 | 0.5 | 0.5 | 18.93 | 0.12 | 0.12 | titolo ok; elenco (11 punti) identico, 1 cm, 1,2 cm, 5 cm ok | contorno blu piu' spesso | ritagliata a 410/624 (dichiarato); fig_new intera ok |
| 13 | 1.12 | 2.0 | 8.75 | 2.1 | 0.89 | 8 testi ok | figurino come 4: nero spesso, barra nera nelle gambe, rosso a macchie; ink 0,58 | ok |
| 15 | 0.5 | 0.75 | 1.25 | 0.0 | 0.0 | tutte presenti (CP1a, Carré, DF, didascalie) | rosso ok | ok |
| 17 | 0.56 | 0.9 | 4.61 | 0.3 | 0.25 | 22 sigle presenti e identiche + 2 didascalie | verde/rosso ok; fig/ piu' vecchia di fig_new | ok |
| 19 | 0.56 | 0.79 | 4.75 | 0.23 | 0.19 | didascalie e 4 pannelli ok | ok | ok |
| 20 | 0.56 | 0.75 | 9.25 | 0.17 | 0.17 | ok | ok | ok |
| 21 | 0.75 | 1.06 | 11.5 | 0.4 | 0.36 | PLAT/DAVANTI/DIETRO presenti ma DAVANTI/DIETRO ingranditi (10 px) e fuori posto rispetto all'originale (7,6 px centrato): fig_new corretta | bottoni ridotti ad archi «c» (orig. cerchi con punto); tratto nero ok | ok |
| 22 | 2.25 | 3.25 | 9.86 | 9.62 | 5.92 | titolo ok; elenco ok (1 cm, 1 cm, 5 cm) | forme del cuneo blu scuro diverse, bordi spessi | ritagliata 514/721 (dichiarato) |
| 23 | 0.75 | 1.25 | 5.25 | 0.51 | 0.35 | titolo, numeri 1-6 (rossi) ok; elenco ok (1 cm, 3 mm, 3 mm, 1 cm) | pezzo 3: tratteggio rosso sporco (tratti scuri); macchie chiare agli angoli dei pezzi 1,5,6 | ritagliata 539/673 |
| 24 | 1.0 | 1.25 | 6.0 | 0.47 | 0.24 | titolo + elenco ok (0,5 cm, 5 cm, 0,5 cm, 7 cm, 5 cm) | contorno verde scuro, spesso e ondulato (orig. sottile grigio-verde); macchia scura angolo orlo | ritagliata 577/711 |
| 25 | 1.06 | 2.25 | 7.91 | 2.61 | 1.32 | 8 testi ok (v.v. +3°) | figurino come 4/13; gancio collo reso «x» | ok |
| 27 | 0.5 | 0.71 | 3.16 | 0.07 | 0.04 | tutte presenti (CP2, v.v. +3°, Fianchetto, Parte centrale, Paramontura, DF, didascalie) | rosso piu' saturo | ok |
| 28 | 0.5 | 0.75 | 3.75 | 0.16 | 0.1 | tutte presenti | fig_new molto migliore (p99 0,75 vs 3,58) | ok |
| 29 | 1.0 | 1.25 | 8.84 | 0.16 | 0.08 | tutte presenti (CP2, v.v. +3°, Paramontura, Centro davanti, 3 righe didascalia) | lato destro dei pezzi ondulato/seghettato; font solo di sistema | ok |
| 30 | 1.0 | 1.25 | 1.68 | 0.02 | 0.0 | tutte le 12 sigle + DF, CP2, v.v., Colletto, didascalie | sbavatura vicino a C2; font di sistema | ok |
| 31 | 1.0 | 1.12 | 1.6 | 0.0 | 0.0 | tutte presenti | ok | ok |
| 32 | 1.0 | 1.25 | 1.77 | 0.01 | 0.0 | titolo ok; elenco ok (1 cm, 5 cm); il sorgente originale e' tagliato a destra sulle righe lunghe | ok | ritagliata 458/532 |
| 33 | 1.0 | 2.46 | 8.5 | 2.32 | 1.53 | titolo + elenco ok (1 cm) | ok | ritagliata 463/522 |
| 34 | 0.79 | 2.69 | 4.6 | 2.15 | 1.48 | titolo + elenco ok (1 cm) | ok | ritagliata 222/269 |
| 35 | 1.46 | 2.75 | 16.25 | 4.5 | 2.37 | 7 testi ok | figurino come 4/13; orli doppi spezzati, bottoni resi come archi; ink 0,59 | ok |
| 37 | 0.75 | 1.03 | 98.62 | 0.27 | 0.21 | 2 righe ok | grigio del tratto piu' scuro dell'originale; ink 0,48 | ok (orig. i37.png) |
| 38 | 0.75 | 1.14 | 1.77 | 0.21 | 0.0 | CP3, Dietro, 2 didascalie ok | ok | ok |
| 39 | 0.71 | 1.0 | 1.8 | 0.03 | 0.0 | CP3, Davanti, 2 didascalie ok | bordo sagoma leggermente ondulato | ok |
| 40 | 0.56 | 0.75 | 1.58 | 0.0 | 0.0 | tutte presenti (13 sigle, DF, CP3, Colletto, didascalie) | bordo sagoma ondulato | ok |
| 41 | 0.56 | 0.75 | 1.25 | 0.0 | 0.0 | tutte presenti (CP3, DF, Sottocolletto/Sopracolletto, didascalie) | rosso piu' saturo | ok |
| 42 | 1.03 | 1.35 | 4.37 | 0.44 | 0.23 | PLAT, titolo, DAVANTI, DIETRO + elenco ok (1 cm, 1 cm) | bordo blu parziale diverso | ritagliata 434/511 |
| 43 | 0.5 | 2.02 | 9.71 | 1.86 | 1.01 | titolo + elenco ok (1 cm) | ok | ritagliata 216/278 |

Controlli sul codice (tutte 32): nessun `<image>` raster; viewBox = originale intero (tranne i 9 ritagli dichiarati: 12, 22, 23, 24, 32, 33, 34, 42, 43); le scritte sono `<text>`, non tracciati; font Figtree (4–28 con @font-face incorporato, 29–43 solo `font-family="Figtree"` senza @font-face: funziona solo se Figtree è installato nel renderer).
Elenchi puntati (fig_new 12, 22, 23, 24, 32, 33, 34, 42, 43): letti a vista affiancati all'originale a 4×: testo, numeri e misure identici (1 cm, 1,2 cm, 5 cm, 3 mm, 0,5 cm, 7 cm). Nel fig_new i testi sono sillabati come nell'originale («da-vanti»); bul.json ha le parole intere. Nei 32/33/34 il carattere ha spaziatura forzata (textLength), solo estetico.

## Difetti trovati
1. **ALTA – versioni vecchie in `fig/`**: per 17, 19, 20, 21, 25, 28 `fig/` (17:54) differisce da `fig_new/` (18:26) e `fig_new` è migliore: 28 p99 3,58→0,75 px (>2 px: 2,96%→0,10%); 20 e 19 p99 1,77→1,0; 17 p99 1,68→1,0. In 21 `fig/` ha DAVANTI/DIETRO a 10 px fuori posto (originale ≈7,6 px centrato). Se il video usa `fig/`, usa le versioni vecchie.
2. **ALTA – figurini 4, 13, 25, 35** (corpo con rappresentazione dei volumi): il disegno nero e rosso è molto più spesso e sporco dell'originale (tratto grigio sottile; rosso con macchie e tratti spezzati); inchiostro 0,58–0,60 sulle sagome piatte; 35: orli doppi spezzati, bottoni resi come archi; 25: gancio collo reso a «x». Contorni entro tolleranza ma fedeltà visiva scarsa.
3. **MEDIA – fig 22**: contorno fuori tolleranza (disegno p99 3,25 px; 9,6% oltre 1,5 px, 5,9% oltre 2 px); forma del cuneo blu scuro del davanti diversa dall'originale; bordi più spessi. Anche 35 (2,4% >2 px, p99 2,75) e 17 `fig/` (0,25%).
4. **MEDIA – fig 21**: bottoni (6) ridotti ad archi «c» invece di cerchi con punto.
5. **MEDIA – fig 23**: tratteggio rosso del pezzo 3 sporco (tratti scuri misti); piccole macchie chiare agli angoli dei pezzi 1, 5, 6.
6. **MEDIA – fig 24**: contorno verde scuro, spesso e ondulato, macchia scura all'angolo dell'orlo (orig. bordo sottile grigio-verde).
7. **BASSA – rossi**: tratteggio più saturo e marcato dell'originale e non uniforme tra le figure (#eb404c, #ec4250, #e6050f, #e30513, #ed5d66; l'originale ≈#ed5d66 nei tracciati).
8. **BASSA – bordi ondulati** su 29 (lato destro dei pezzi), 39, 40, 30 (sbavatura a C2); fig 4: titolo con spaziatura allargata; 9/27/28: «DF» più piccolo.
9. **BASSA/MEDIA – font**: 29–43 senza @font-face (dipendono dal Figtree di sistema).
10. Didascalie in Figtree invece del serif dell'originale (scelta voluta, contenuto identico).

## Difetti corretti
Nessuno (non correggo).

## Difetti residui (tutti quelli sopra, nessuno risolto)
Gravità: 1 alta, 2 alta, 3–6 media, 7–10 bassa.

## Cosa NON ho verificato
- Rette (1,5 px) e curve (2 px) **non separate**: soglia applicata al contorno intero (non ho estratto le primitive). Le percentuali sono su tutti i punti.
- Le scritte le ho confrontate a vista con ingrandimento circa ¼–½ della scala 4×, non una per una al pixel; OCR (tesseract) troppo rumoroso per decidere. Sigle piccole delle fig. 7, 10, 17 controllate come elenco, non a 4× singolarmente.
- Colori misurati solo a campione (dominanti e rossi); nessuna misura per fill di ogni pezzo.
- Non ho controllato il video né quale cartella (`fig/` o `fig_new/`) sia stata montata; per i 9 ritagli ho misurato `fig/` (ritagliata) e, a parte, `fig_new` intera (in 24 `fig_new` intera dà p99 9,5 px solo perché confronta anche il carattere dell'elenco, non il disegno).
- Le figure 8, 11, 16, 18 non erano nell'elenco e non sono state controllate (la lista data ne contiene 32, non 31).
