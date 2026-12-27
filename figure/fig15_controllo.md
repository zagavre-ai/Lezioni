# Figura 15 · controllo

Metodo: SVG ricavato dai pixel dell'originale (`image15.png` del pptx): riempimenti = poligoni di colore piatto, linee = tracciati dello scheletro con spessore e colore misurati sull'inchiostro (uno spessore per ogni tratto), tratteggi = segmenti veri, punti = cerchi, scritte = `<text>` Figtree (incorporato) posizionate sul riquadro della scritta originale. viewBox = dimensioni intere dell'originale (607×664). Nessun `<image>`, nessuna scritta tracciata, niente potrace.

## Misure (rasterizzazione a 4×, scritte escluse, px dell'originale)
| direzione | media | p95 | p99 | max | % >1,5 px | % >2 px |
|---|---|---|---|---|---|---|
| originale → disegno | 0.19 | 0.5 | 0.5 | 1.25 | 0.0 | 0.0 |
| disegno → originale | 0.19 | 0.5 | 0.5 | 1.03 | 0.0 | 0.0 |

Rapporto inchiostro disegno/originale: 1.00.

## Scritte (testo esatto, Figtree; dimensioni font nel viewBox: 10.99, 11.0, 11.14, 11.18, 11.31, 11.61, 14.13, 14.29 px)
- CP1a
- v.v. +6°
- Dietro
- DF
- CP1a
- v.v. +6°
- Carré sovrapposto
- DF
- Mappa del dietro del cappotto a doppio petto.
- Sagome del dietro e del carré sovrapposto

## Controllo a vista (4×)
- Scritte controllate una per una: «CP1a», «v.v. +6°», «Dietro», «DF» (ruotato, nel dietro), «CP1a», «v.v. +6°», «Carré sovrapposto», «DF» (ruotato, nel carré), didascalie «Mappa del dietro del cappotto a doppio petto.» e «Sagome del dietro e del carré sovrapposto». Tutte identiche all'originale, lettera per lettera, anche accento di «carré» e il punto finale della prima didascalia.
- Colori: azzurro (10,186,238) come l'originale; tratteggio rosso e linee grigie (111,111,110). Il tratteggio rosso è al posto giusto (±1 px) ma i trattini sono un po' irregolari di forma.
- Nell'originale il carattere delle scritte è un serif; qui Figtree, come da regola. Le scritte bianche sono piccole come nell'originale (font 11 px nel viewBox alto 664; a figura alta 1080 px sono ≈ 18 px, sotto i 22 richiesti): è la dimensione dell’originale, dichiarato.
- Residui: il contorno dei pezzi azzurri ha un filetto grigio sottile; i tre tratteggi rossi sono 113 px di inchiostro totale, contro 57 (conteggio a pixel puri) dell'originale che ha rosso più sfumato.
- Dopo il controllo separato (correzioni): (1) tratteggio rosso rifatto regolare: ogni linea tratteggiata è ora una serie di trattini tutti uguali (2,1 px × 1,15 px, tagli netti), allineati su una retta adattata ai centri misurati (passo 3,8–4,0 px, leggere inclinazioni mantenute: x 190,6→192,3 sul verticale, y 158,6→157,2 sul tratteggio in alto), buchi riempiti con la fase misurata e la linea prolungata dove l'originale ha ancora rosso; spariti i puntini tondi di taglia diversa. Controllo rosso (redcheck): 0 % dei pixel rossi a più di 2,5 px dall'altro, nei due sensi. (2) Le due tacche a uncino (≈(95,122) e (101,206)) rifatte con angoli retti come nell'originale. (3) Contorno grigio della sagoma del carré: ora continuo e senza fessure bianche (riempimento azzurro sotto la linea, tratto 0,38 px). (4) Contorno grigio della sagoma azzurra del dietro: l'originale ha un bordo morbido grigio-azzurro (pixel di bordo ≈(142,163,168)); lo tengo come filo sottilissimo (0,3 px) perché senza di lui il poligono azzurro risulta frastagliato di circa 1 px. Residuo: il filo c'è, più netto del bordo sfumato dell'originale.
- Scarti 4× dopo le correzioni: vedi tabella (p99 ≤ 0,5 px).
