# Figura 31 – Sottocolletto / sopracolletto (627×466)
## Metodo
Semi-automatico (strumento `w1/tool`: `build.py`, `vec.py`, `compare.py`, `view.py`, cfg `cfg/figN.py`). Riempimenti = poligoni (contorni a 4×), linee = tracciati dello scheletro con spessore calibrato, scritte = `<text>` font-family Figtree posizionate sul riquadro dell’originale. Nessun elemento `<image>`, nessuna scritta tracciata. viewBox = dimensioni intere dell’originale. Opzioni cfg usate: OPEN, FILLEXCL, FILLSTROKE_ATTR, MINLEN (correzione della coordinatrice) più, aggiunte da me: FILLMASKS (maschera di riempimento personalizzata), HOLES (anello azzurro con fill-rule evenodd), FILLBLUR, TEXTFIT (corpo scritta limitato anche in altezza + textLength), CMPEXCL (zone di scritte escluse dal confronto).

Sagome piene: maschera "blu" = (B−R)>114 (bordo netto, niente zigzag sul lato inferiore con il filo grigio chiaro); bordo sottile = stroke del path di riempimento (#8a8a8a, 0,6 px). Diritto filo (linea dentro la sagoma, colore misto blu/grigio) aggiunto a mano con `extra` (x=235,45; y 16,6→120,3 e 462,6→567,2; #5a5a5a, 0,75 px). Mappa centrale: contorno grigio da scheletro, tratteggio rosso (237,93,102) come segmenti (redmask limitata a y 200–370 per escludere 2 puntini rossi spuri sulle scritte).

## Misure compare.py (a 4×, scritte escluse)
media 0,36 · p95 0,79 · p99 1,00 · max 1,46 · %>1,5 = 0,00 · %>2 = 0,00 · rapporto inchiostro 0,98

## Scritte (tutte `<text>` Figtree)
| testo | tipo | colore | corpo px |
|---|---|---|---|
| CP2 | Regular | bianco | 9,95 |
| DF (ruotata −90°) | Regular | bianco | 9,96 |
| v.v. +3° | Regular | bianco | 9,18 |
| Sottocolletto | Regular | bianco | 10,35 |
| Sagoma del sottocolletto raddoppiato | Regular | grigio #757276 | 13,60 |
| Mappa del sottocolletto con relativa maggiorazione | Regular | #757276 | 13,88 |
| per ottenere la sagoma del sopracolletto | Regular | #757276 | 13,88 |
| CP2 | Regular | bianco | 9,95 |
| DF (−90°) | Regular | bianco | 10,16 |
| v.v. +3° | Regular | bianco | 9,18 |
| Sopracolletto | Regular | bianco | 10,62 |
| Sagoma del sopracolletto | Regular | #757276 | 13,70 |

## Difetti
- Corretti: alone bianco tra riempimento e tratto; bordo inferiore a zigzag; diritto filo mancante (dentro il riempimento); due puntini rossi spuri sotto le scritte della mappa.
- Residui: le tacche (piccoli rettangoli sul bordo inferiore) sono leggermente arrotondate (entro 2 px); la linea del diritto filo e del contorno è un po' più scura dell'originale (sfumata); font originale con grazie sostituito da Figtree (come da regola).
- Avvertenze: controllo fatto dallo stesso disegnatore (serve la verifica di una sessione diversa, CLAUDE.md §8).

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Scritte verificate parola per parola (CP2, DF ruotato, v.v. +3°, Sottocolletto, Sopracolletto e le tre didascalie). Il massimo alto di compare (31 px) è dovuto alle linee del diritto filo e alla scritta DF spostata di circa 2 px, non ai contorni, che sono entro 1 px. Residui non bloccanti: curve dell'orlo un po' poligonali, piccola gobba a (275,586), occhielli agli angoli del tratteggio rosso, puntini rossi più radi in alto.
