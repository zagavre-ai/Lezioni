# Figura 8 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image8.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (545×645). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.19 | 0.5 | 0.56 | 2.57 | 0.11 | 0.02 |
| disegno → originale | 0.18 | 0.5 | 0.5 | 1.06 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.0, 10.88, 11.0, 11.18, 11.6, 14.13, 14.29 px)
- CP1
- v.v. +6°
- Dietro
- DF
- CP1
- v.v. +6°
- Paramontura
- DF
- Mappa del dietro
- Sagome del dietro e della paramontura

## Misure e verifica a vista (aggiunte a mano)
- Scarti 4× (cmp.py): orig→svg p99 0,56 px, max 2,57; svg→orig p99 0,50 px, max 1,06. Oltre 2 px: 0,02 %. Rapporto inchiostro 30038/29956 = 1,003.
- Colori: fondo azzurro (10,186,238) = pixel dell'originale; grigio (111,111,110); tratteggio rosso (235,64,76). Tutti e tre i tratteggi orizzontali e quello verticale in basso sono presenti.
- Scritte vere `<text>` Figtree, bianche sull'azzurro, verificate a vista una per una: CP1, v.v. +6°, Dietro, DF (verticale), CP1, v.v. +6°, Paramontura, DF (verticale); didascalie «Mappa del dietro» e «Sagome del dietro e della paramontura».
- Difetti residui: (1) le scritte originali sono piccole (≈11 px di corpo su 645 di altezza): a figura alta 1080 px sono ≈18 px, sotto i 22 richiesti; non le ho ingrandite per restare fedele alla posizione. (2) Il tratteggio rosso è reso con tratti più marcati dell'originale (conteggio pixel rossi 222 contro 59 dell'originale sfumato; inchiostro totale uguale). (3) Il grigio ha picco più scuro dell'originale (stessa quantità di inchiostro, spessore 0,73 px contro tratto sfocato). (4) Le tacche piccole sono ricalcate ma con contorno leggermente poligonale (entro 0,5 px). (5) Il controllo con agente separato non è stato fatto.
- Controlli aggiuntivi (solo grigio / solo rosso, zona mappa): grigio orig→svg p99 0,75 px (max 1,75), svg→orig p99 1,90 px (max 3,95: etichette/didascalie con carattere diverso); rosso: 0 % dei pixel rossi dell'originale a più di 2,5 px dall'SVG e viceversa.
- Dopo il controllo separato: le due scritte «DF» ruotate erano più piccole dell'originale (9 px contro ≈12 di lunghezza). Misurate sull'originale (ingombro dell'inchiostro bianco): altezza maiuscole 7 px, lunghezza 12 px → corpo 10 px, centrate sull'inchiostro originale. Momenti d'inchiostro orig/svg del primo DF: centro (344,12; 271,64) / (344,31; 271,63). Il serif dell'originale resta un po' più pesante (massa d'inchiostro 0,87 volte). Scarti 4× invariati (p99 0,56 / 0,50).
