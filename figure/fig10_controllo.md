# Figura 10 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image10.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (586×618). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.34 | 1.0 | 1.25 | 3.0 | 0.47 | 0.19 |
| disegno → originale | 0.26 | 0.56 | 0.75 | 1.0 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.01.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.6, 10.87, 10.88, 11.3, 11.31, 14.13, 14.29 px)
- CP1
- v.v. +6°
- Cappuccio
- DF
- Mappa del cappuccio
- Sagoma del cappuccio
- E3
- A4
- R2
- R1
- R5
- E1
- F
- A3
- A2
- E2
- R4
- R6
- A1
- E
- R
- R3

## Misure e verifica a vista (aggiunte a mano)
- Scarti 4× (cmp.py, scritte mascherate): orig→svg p99 0,75 px (max 3,01; 0,12 % dei pixel oltre 2 px); svg→orig p99 0,56 px (max 1,25). Rapporto inchiostro 17034/16865 = 1,010.
- Controllo separato sul solo grigio (greycheck.py, pixel a bassa saturazione): ogni pixel grigio dell'originale è entro p99 0,90 px dall'SVG (max 2,76). Verifica diretta di 4 colonne sulla curva F–E1: stesse ordinate entro 0,5 px.
- Controllo sul solo rosso (redcheck.py): dopo il ripristino dei puntini rossi cancellati sotto le etichette (A1, E, A3, A2, R4…, 20 aggiunti), 0 % dei pixel rossi dell'originale a più di 2,5 px dal rosso dell'SVG; l'SVG ha lo 0,5 % di rosso in più a più di 2,5 px (due zone, a sinistra in basso e in alto a destra).
- Colori: azzurro (10,186,238); grigio (111,111,110); tratteggio rosso (235,64,76); etichette azzurre (0,160,229) e grigie (111,111,110) come nell'originale.
- Correzioni a mano sull'uscita automatica: ponti di 23 piccoli buchi del filo grigio dove passa il tratteggio rosso; doppio filo sotto i puntini rossi vicino a R5 sostituito da un solo tratto; etichette A2, R, E3, E1 posizionate a mano.
- Scritte vere `<text>` Figtree, verificate a vista una per una: A3, A2, E3, E2, R4, R6, A4, A1, E, R, R3, R2, R1, R5, E1, F; «Mappa del cappuccio», «Sagoma del cappuccio»; sulla sagoma CP1, v.v. +6°, Cappuccio, DF (verticale). Colore giusto per ciascuna (azzurre: E3, A4, R2, R1, R5, E1, F; grigie le altre).
- Difetti residui: (1) etichette e scritte piccole come nell'originale (≈11 px di corpo su 618 di altezza: a figura alta 1080 px ≈19 px, sotto i 22 richiesti; non ingrandite). (2) Il carattere originale è un serif, qui Figtree. (3) I puntini rossi sono un po' più tondi/marcati dell'originale. (4) La punta del triangolo R2 ha un doppio filo sottile (≈0,5 px). (5) Controllo con agente separato non fatto.
- Dopo il controllo separato (correzioni): (1) «DF» ruotato misurato sull'originale (altezza maiuscole 7 px, lunghezza 12,5 px): corpo da 9 a 10,6 px, centrato sull'inchiostro originale. (2) Tratteggio rosso rifatto: i 724 puntini/trattini irregolari (cerchi di raggio diverso e trattini storti) sono stati raccolti in 16 catene lungo le linee tratteggiate dell'originale, lisciate e ricampionate a passo uguale; ogni trattino ora è identico (1,6 × 1,0 px, tagli netti, orientato lungo la linea). Spariti i puntini grossi e le doppie linee rosse vicino a R4/R6 e al bordo del cappuccio (prima 2–3 file parallele). Controllo rosso: 0 % dei pixel rossi dell'originale a più di 2,5 px dall'SVG; 0,4 % di quelli dell'SVG (73 pixel, tra F e E e vicino a E3, dove le catene si incrociano). Il rosso dell'originale è più pallido (sfumato); il nostro ha il rosso pieno. (3) Puntino nero di E3 rimesso: cerchio r 1,55 a (117,3; 18,4), come il punto dell'originale (prima c'era solo un trattino). (4) Uncino della linea A4–F in basso a sinistra (≈(52,285–304)): tolti 8 frammenti sottili doppi; la linea scende dritta fino al punto F e la diagonale E–F arriva ora fino al punto F. Nota: l'uncino indicato a ≈(75,272) non l'ho trovato in quel punto; ho corretto quello vicino a F, l'unico presente.
- Scarti 4× dopo le correzioni: vedi tabella (orig→svg p99 1,25 px, ≤ 2 px). Residui: rosso più saturo dell'originale; carattere Figtree al posto del serif; il grigio ha picco più scuro.
