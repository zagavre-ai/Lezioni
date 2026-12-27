# Controllo indipendente image18.svg (3880x1088) vs image18.jpeg

Render: playwright chromium 3880x1088 -> ctl18/render.png. grep '<image|base64' = 0 (nessuna immagine incorporata). Soglia inchiostro: non-bianco (somma RGB < 615).

## Inchiostro entro 2/4/8 px (originale->disegno | disegno->originale)
| Schema | 2 px | 4 px | 8 px | inverso 2/4/8 |
|---|---|---|---|---|
| A meandri (x0-1300) | 97,7 / 98,7 / 99,7 | | | 98,1 / 99,1 / 99,9 |
| B cerchi interlocking (x1300-2560) | 93,8 / 96,9 / 99,7 | | | 94,3 / 96,9 / 99,5 |
| C spirali (x2560-3880) | 96,3 / 97,8 / 99,2 | | | 96,1 / 97,5 / 99,2 |
(formato: 2px / 4px / 8px)

## Difetti (zona, entità)
- Rette/curve: nessuna deviazione geometrica oltre 2 px rilevata nelle forme principali; i residui >4 px sono: 
  - A, x434-575 y768-849: tratto orizzontale centrale del meandro che nel disegno sporge a destra oltre la parete verticale (originale si ferma sulla parete), ~11 px; il riempimento grigio è leggermente diverso (originale con sfumature JPEG).
  - A/C, x3075-3091 y365-471 (schema C): striscia viola tenue dell'originale (artefatto/ombra) resa come banda piatta più larga (~14 px vs ~5 px), scarto max 67 px sul lato mancante (inchiostro debole, non una linea vera).
  - C, x3701-3780 y328-359 e x3589-3653 y334-398: scarti 19-20 px su un dettaglio della spirale (sagoma da ricontrollare).
  - Tutte le scritte: scarti 9-18 px sui singoli glifi.
- Colori: sfondo originale (241,239,240) vs disegno (239,238,239): fedele. Differenza media assoluta sui pixel di inchiostro in comune ~13/255; inchiostro medio leggermente più scuro nel disegno (B: 119 vs 129; C: 63 vs 68), cioè tratti un po' più pieni. Pixel con differenza >120: 4,6% della figura.

## Scritte
Testo presente e identico nei tre titoli: «SCHEMA DEI MEANDRI E GRIGLIE», «SCHEMA DEI MOTIVI A CERCHI / INTERLOCKING» (due righe come l'originale), «TECNICA E COSTRUZIONE DELLE SPIRALI».
Posizione/dimensione (bbox orig -> disegno): t1 x93-1110 y973-1025 -> x96-1104 y974-1023; t2 x1434-2377 y916-1045 -> x1437-2370 y918-1042; t3 x2613-3841 y980-1031 -> x2614-3834 y980-1029. Scarti 3-7 px su bordi, altezza -3 px. 
Difetto: il carattere è Figtree (a=tratto più pesante, lettere più larghe/diverse) invece del geometrico sottile dell'originale; forma dei glifi diversa (scarto fino a 18 px), anche se testo identico. Nell'originale il titolo C è sgranato (JPEG).

## Verdetto
NON conforme al criterio §8 alla lettera: la geometria dei tre schemi è entro tolleranza nella gran parte (>=96,9% entro 4 px, >=99,2% entro 8 px), ma restano difetti: (1) glifi dei titoli con font diverso e più pesante (fino a 18 px), (2) segmento meandro sporgente ~11 px, (3) striscia viola in C resa piatta/larga, (4) dettaglio spirale con scarto ~20 px. Controllo non esteso a tutte le rette/curve una per una: il confronto è per-inchiostro e per blob (237 blob >4 px orig→disegno, 193 inverso, la maggior parte testo).
