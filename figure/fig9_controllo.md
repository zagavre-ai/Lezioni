# Figura 9 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image9.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (839×668). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.22 | 0.5 | 1.03 | 41.72 | 0.19 | 0.02 |
| disegno → originale | 0.22 | 0.5 | 0.75 | 11.26 | 0.27 | 0.26 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.0, 10.4, 11.3, 12.13, 12.26, 13.3, 13.7, 13.82, 13.91, 14.08, 14.14, 17.05, 17.43, 17.51, 17.56, 17.66, 17.7, 17.71, 17.8, 17.97 px)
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
- Dopo il controllo separato (correzioni): (1) «DF» ruotati: misurati sull'originale (altezza maiuscole 7–9 px, lunghezza 12–16 px) e portati da 9 a 12,9 px nei tre pezzi grandi; nel pezzo piccolo a (500,345) e nel listino a (516,394) 9,5 e 10 px, riposizionati accanto alla loro linea del filo (prima il «DF» del pezzo piccolo era spostato lungo la linea). (2) «Para-» / «montura» del pezzo piccolo: corpo 11,3 px (non più grande dell'originale: confronto dei momenti d'inchiostro, deviazione standard lungo l'asse 10,86 contro 10,98 px), angolo −65°/−67°, centro dell'inchiostro a (523,1; 335,7) contro (523,4; 335,9) dell'originale. Misura corretta rispetto al difetto segnalato («troppo grande»): a vista e a momenti il corpo 11 era giusto, erano l'angolo (3–4° troppo piatto) e il centro (1,5 px più in basso) a essere sbagliati. (3) Spuntone a (174,97): tolto lo stelo sottile, la punta è ora un vertice netto a (174,4; 96,9) come nell'originale. (4) Doppio filo a (118–128,28–33): tolti i frammenti, il lato obliquo è un'unica retta fino all'angolo (127,7; 32,5). (5) Pince a (110–125,190–277): i frammenti, il rettangolino a (114,239) e la linea ondulata sono stati tolti e sostituiti con due rette; posizione delle due linee misurata riga per riga sull'originale ogni 6 px (scarto ≤ 0,8 px, ad es. a y=226 sinistra 114,2/114,2, destra 117,2/118,0). (6) Tratteggio rosso rifatto regolare: trattini tutti uguali (1,9 × 1,15 px, tagli netti) su rette adattate ai centri misurati (passo 4,8–4,9 px; i verticali sono leggermente inclinati, x 34,9 → 33,2 e 118,3 → 114,6, come nell'originale), buchi riempiti in fase, tratteggio corto a y=32,5 completato (4 trattini). Controllo rosso: 0 % dei pixel rossi dell'originale a più di 2,5 px dall'SVG; 0,2 % di quelli dell'SVG (dubbi a (110,210–230), 21 pixel). (7) Punto di riferimento a (281,278): ridotto e con centro chiaro come nell'originale.
- Scarti 4× sopra: «Para-»/«montura» sono tolti dal confronto (testo non presente nell'originale ripulito). Residui: il carattere resta Figtree (l'originale è un serif); le scritte DF pesano ≈0,87 dell'originale.
