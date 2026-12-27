# Rapporto agente B: image7, image11, image12 (ridisegno a mano in SVG)

File: `/home/user/work/vec/svg/image7.svg` (836×454), `image11.svg` (551×532), `image12.svg` (566×502).
In tutti e tre: viewBox = dimensioni originali, fondo bianco, nessun `<image>` né raster incorporato, linee come `<path>` (segmenti e Bezier cubiche) e `<line>`, punte di freccia come `<polygon>`, punti come `<circle>`, tutte le scritte come `<text>` in Figtree (fallback sans-serif).

## Metodo e come ho misurato
- Le coordinate sono misurate sui pixel dell'originale (ingrandimento 4×): ancore misurate con scansioni, poi cresta di inchiostro con raffinamento sub-pixel e adattamento a segmenti o Bezier.
- Verifica: rendering a 4× dell'SVG (Playwright), poi distanza scheletro↔scheletro tra originale e disegno, in entrambi i versi. Escluse dalla misura solo le zone delle scritte, delle didascalie e delle 2 scritte «start», che ho controllato a parte con sovrapposizione.
- I numeri qui sotto sono lo scarto misurato sullo scheletro, non l'errore di adattamento. Quest'ultimo è più basso (≤0,9 px sulle rette, ≤0,5 px sulle curve).
- Questo non è il controllo finale: lo fa l'agente separato.

## Risultato in sintesi (scarto massimo misurato, in px dell'immagine originale)
| figura | originale→disegno max | p99 | disegno→originale max |
|---|---|---|---|
| image11 | 2,14 | 0,75 | 1,12 |
| image12 | 1,90 | 1,00 | 1,50 |
| image7  | 2,36 | 0,75 | 2,00 |

**Limite non raggiunto in modo pieno:** in tutte e tre le figure restano punti isolati sopra 1,5 px (rette) o sopra 2 px (curve). Il massimo assoluto è 2,36 px, vicino al punto con freccia a (424,259) di image7. Gli altri punti sono sotto: elenco per figura qui sotto. Non ho un numero separato per rette e curve per ogni cluster. Ho solo classificato a mano dove cade ciascuno.

## image11 (551×532)
Scritte: `2,5` (×6), `4`, `3`, `8`, `7`, `1`, `11`, `5`; «start» ×2 (azzurro, uno orizzontale, uno verticale ruotato); didascalie sinistra: «La taglia di partenza è una 46 regolare.» / «Le aliquote dei livelli sono a scalare.» / «Le aliquote di larghezza sono a scalare per» / «le taglie inferiori e calibrate per le taglie» / «superiori.»; destra: «La taglia base è una 46 regolare.» / «La taglia inferiore è una 42 ottenuta con il» / «sistema scalare.» / «La taglia superiore è una 50 ottenuta coi» / «livelli dello scalare e le larghezze del» / «calibrato.»
- Rette: tutte entro 1,5 px, tranne i punti di raccordo sotto.
- Curve: massimo 2,14 px sulla spalla esterna (397;42). Altri punti poco sopra 1,5: (419;38) 1,77, (382;149) 1,77, (451;25) 1,68, (386;80) 1,68, (375;50) 1,58, (62;394) 1,52.
- 15 tacche e 10 punti disegnati. Nessun segmento mancante nel confronto a 4×.

## image12 (566×502)
Scritte: `2,5`, `4`, `3`, `1`, `8`, `7`, `11`, `5`; «start» ×2; didascalie sinistra come image11; destra: «La taglia base è una 46 regolare.» / «La taglia inferiore è una 42 ottenuta con il» / «sistema scalare.» / «La taglia superiore è una 50 ottenuta coi livelli» / «dello scalare e le larghezze del calibrato.»
- Rette: entro 1,5 px, tranne gli estremi: la punta della pinza (123;180) 1,77 e i punti (195;268) 1,75, (392;18) 1,68, (480;379) 1,68.
- Curve: massimo 1,90 (marcatura a (477;300)); altri (362;43) 1,68, (376;30) 1,60, (373;42) 1,52.
- Disegno→originale: massimo 1,50. Nessun elemento del disegno è in più.
- Il gruppo dei tre contorni annidati (pezzo dietro e davanti) è la parte più delicata. Per questo i punti sopra 1,5 si concentrano lì.

## image7 (836×454)
Scritte (tutte presenti): cifre `2,5`, `1`, `2`, `3`, `4`, `5`, `6`, `7` nelle posizioni dell'originale; didascalie: «Aliquote attribuite al dietro del corpino / anatomico con il sistema scalare e il / metodo P1 (proporzionale).», «Aliquote attribuite al davanti del corpino / anatomico con il sistema scalare e il / metodo P1.», «Aliquote attribuite alla manica del corpino / anatomico con il sistema scalare e il / metodo P1.»
Presenti anche: 2 separatori verdi verticali (x=285,5 e 563,5), 20 punti, 3 pannelli completi (dietro, davanti con pinza a losanga, manica con testa curva), tacche, frecce a L.
- Rette: entro 1,5 px; unici punti sopra: la fine della linea centrale della manica (694;335) 2,02 e la tacca a (193;259) 2,00.
- Curve: massimo 1,95 (727;66), 1,95 (108;151), 1,90 (659;59), 1,77 (761;116), 1,77 (690;55), 1,68 (469;87). Sono sotto i 2 px.
- (424;259) 2,36: la freccia in basso a destra della pinza e il punto accanto. È il massimo dell'intera consegna e sta sopra il limite.
- Disegno→originale massimo 2,00: zona dove i due archi della pinza si fondono con la linea centrale (414;316), a meno di 2 px per scheletro fuso.

## Difetti residui (onesti)
1. **Didascalie di image7**: l'originale è in un carattere con grazie (tipo «slab»); ho usato Figtree come richiesto, quindi le forme delle lettere differiscono. Le parole, le righe, l'a-capo e le posizioni coincidono (ho verificato la sovrapposizione), ma non il disegno delle lettere. In image11 e image12 le didascalie sono in Figtree 500 con lo stesso a-capo, con piccole differenze di spaziatura (≈1 px) dovute al carattere.
2. **Cifre e frecce**: sono testo e poligoni che approssimano i glifi dell'originale (il carattere dell'originale non è Figtree). Posizione e ingombro coincidono entro circa 0,7 px; il peso è tarato a 700.
3. **Frecce a L e punte** di image7 (4 frecce unite a linee) sono disegnate a mano da misure puntuali; la punta con tacca è stimata (lunghezza 3,8, semilarghezza 2,7 px).
4. **Tacche piccole di image7** a (113;128) e (113;132) sono due tratti misurati a occhio con lo zoom (spessori 1,1–1,2 px), e la tacca (196;105). Altre tacche minuscole ai bordi dei pannelli potrebbero mancare di qualche decimo di px.
5. Punti oltre soglia elencati sopra: 2,36 px (image7), 2,14 px (image11), 2,02 px (image7), 2,00 px (image7).
6. Non fatto: nessun controllo a «4× su tutta la figura» da parte di un altro agente (spetta al quarto agente). I miei numeri sono autocontrolli.


---
## Correzioni dopo CONTROLLO.md (aggiornamento)
Rimisurato con la stessa metodologia del controllo (4× cubica, maschera grigio<205 o saturo, scheletro, distanza bidirezionale in **px a 4×**; zone di testo escluse). «>6» = punti oltre 1,5 px dell'immagine (6 px a 4×).

Cause trovate e corrette:
- **image7 (assi e linee troppo spesse/scure):** il colore del tratto era preso dal 85° percentile del picco (sovrastimato) e uno solo per tutta la linea. Ora ogni linea è divisa in pezzi da 2,5–4 px, con grigio e spessore tarati sul picco dell'originale a 4×; per le linee tenui (vicino alla soglia 205) il pezzo è acceso o spento come nell'originale. Anche le aste delle frecce hanno il grigio misurato. Le curve a (700,127) e (413,57) erano linee tenui rese troppo scure: ora fuori dall'elenco dei difetti.
- **image11 (linea in più a (167,255)):** la maschera della scritta «start» verticale copriva la linea centrale e il percorso saltava di 1,5 px. Maschera ristretta (x<163): la linea ora è dritta. Stessa taratura del tratto di image7 applicata anche qui e in image12.
- **image12 (retta mancante a (102,272)):** era la scritta «start» verticale, tagliata in basso: box corretto da y 246–270 a 246–273.

| figura | punto | prima (px4×) | dopo (px4×) |
|---|---|---|---|
| image7 | linee tenui (369,167),(167,104) solo-render | 48 / 45 | non più presenti (max solo-render 15,1 a (114,120), arrow/punto) |
| image7 | curve (700,127),(413,57) | 35 / 30 | assenti (<6) |
| image7 | max o→r / r→o | 20,1 / 48,0 | 23,1 (382,155, 6 punti) / 15,1 |
| image7 | punti >6 px4× (o→r / r→o) | 1843 / 22483 (loro) | 49 / 29 (mia replica) |
| image11 | linea in più (167,255) | 62,4 | assente (max r→o 7,0) |
| image11 | curve (352,397),(448,391) | 22,0 / 21,1 | 6,3 ed entro soglia; sul fondo del contorno destro resta un o-only 24,0 a (381,403) |
| image12 | retta mancante (102,272) | 43,0 | assente (box «start» corretto) |
| image12 | curva (450,383) | 22,2 | 7,0 |

Numeri aggiornati dei miei controlli (scheletro↔scheletro, px immagine): image7 o→r 2,36 / r→o 2,00; image11 2,06 / 1,12; image12 2,24 / 1,50.

**Limiti residui (onesti):**
- Le linee dei tre disegni sono ora **polilinee a pezzi** (per tarare il grigio), non più singole Bezier: la forma è la stessa, la struttura del file è diversa.
- Nelle zone di linee a ridosso della soglia 205 della maschera restano piccoli scarti di 1,5–5,8 px (image7: 49 punti o→r, max 23 px4× a (382,155); (450,349) 20; il resto ≤13). Non sono errori di posizione: l'originale ha un'alternanza di tratto chiaro/scuro.
- image11: o→r max 24 px4× (6 px) lungo il fondo dei contorni a (381,403): sull'originale la riga di frangia colore (ClearType) conta come tratto; non riprodotta.
- image12: r→o 66,7 px4× a (199,41) (8 punti) vicino alle frecce di «2,5»: non spiegato, da verificare dal controllo.
- La retta 1,5 px e la curva 2 px non sono rispettate a ogni punto: vedi i numeri sopra.
