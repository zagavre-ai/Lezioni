# Figura 9 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image9.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (839×668). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.21 | 0.5 | 0.79 | 41.72 | 0.2 | 0.09 |
| disegno → originale | 0.21 | 0.5 | 0.75 | 11.26 | 0.27 | 0.26 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 9.0, 11.0, 12.13, 12.26, 13.3, 13.7, 13.82, 13.91, 14.08, 14.14, 17.05, 17.43, 17.51, 17.56, 17.66, 17.7, 17.71, 17.8, 17.97 px)
- DF
- CP1
- v.v. +6°
- Davanti
- CP1
- v.v. +6°
- Paramontura
- DF
- CP1
- v.v. +6°
- Paramontura
- DF
- DF
- DF
- Listino
- sopratasca
- DF
- Tasca
- Mappa del davanti
- del montgomery
- Sagome del davanti, della paramontura
- ancora in due pezzi, del listino sopratasca
- e della tasca
- Sagoma della paramontura
- dopo la fusione delle
- due parti per evitare di
- sovrapporre lo spessore
- delle due riprese

## Misure e verifica a vista (aggiunte a mano)
- Scarti 4× (cmp.py, scritte mascherate): orig→svg p99 0,79 px; svg→orig p99 0,75 px; media 0,21 px. Pixel oltre 2 px: 0,09 % (orig→svg), 0,26 % (svg→orig). Il massimo isolato (41,7 px) cade nelle zone mascherate attorno alle scritte del listino e della tasca: a vista il contorno coincide (controllato a 6× con affiancato). Rapporto inchiostro 73104/72941 = 1,002.
- Le due parole inclinate «Para-» e «montura» (pezzo piccolo) non si misurano col confronto: per il confronto sono state tolte dall'SVG e dall'originale ripulito; posizione e angolo (−62°) stimati a vista, scarto di 1–2 px rispetto all'originale.
- Colori: azzurro (10,186,238), grigio (111,111,110), tratteggio rosso (235,64,76); tratteggi rossi verticali e orizzontali della mappa presenti; tratteggio grigio della «ripresa» nella terza sagoma presente.
- Scritte vere `<text>` Figtree, verificate a vista una per una: DF (×6, i verticali), CP1 ×3, v.v. +6° ×3, Davanti, Paramontura ×2, Para-/montura (inclinato), Listino sopratasca (2 righe), Tasca; didascalie: «Mappa del davanti / del montgomery», «Sagome del davanti, della paramontura / ancora in due pezzi, del listino sopratasca / e della tasca», «Sagoma della paramontura / dopo la fusione delle / due parti per evitare di / sovrapporre lo spessore / delle due riprese». Nessun taglio: l'ultima riga della didascalia a destra è dentro il viewBox.
- Difetti residui: (1) scritte bianche piccole come nell'originale (≈11 px di corpo su 668 di altezza: a figura alta 1080 px sono ≈18 px, sotto i 22 richiesti; non ingrandite per restare fedeli). (2) Il carattere dell'originale è un serif, qui Figtree (richiesto): forma delle lettere diversa, posizione e ingombro uguali. (3) Tratteggio rosso più marcato dell'originale sfumato (667 contro 148 pixel rossi), inchiostro totale uguale; grigio con picco più scuro (stessa quantità di inchiostro). (4) Le tacche piccole hanno contorno leggermente poligonale (entro 1 px). (5) Controllo con agente separato non fatto.
- Controlli aggiuntivi (solo grigio / solo rosso, zona mappa): grigio orig→svg p99 1,06 px (max 2,46), svg→orig p99 2,80 px (max 5,59: didascalie e scritte con carattere diverso); rosso: 0,2 % dei pixel rossi dell'originale e 0,6 % di quelli dell'SVG a più di 2,5 px dall'altro.
