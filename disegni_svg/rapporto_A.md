# Rapporto gruppo A — image6, image13, image8

Metodo: coordinate lette a mano su ritagli ingranditi con griglia, poi affinate al sotto-pixel (baricentro dell'inchiostro lungo la normale). I fasci di linee parallele (aliquote) sono tracciati per creste o per estensione della banda. SVG scritti da script Python da tabelle di coordinate: nessun ricalco automatico, nessun `<image>`. Misura: maschere a 4× (soglia), distanza orig→render e render→orig, in px originali. Le differenze di glifo del testo (serif → Figtree) gonfiano le cifre nelle zone di scritte.
Tutti gli SVG: viewBox/width/height uguali all'originale, fondo `<rect>` bianco, testo reale in Figtree (fallback sans-serif), refusi mantenuti.

## image13.svg (450×662) — completa
Scritte: «Esempio di procedimento manuale» (bianco su banda arancione #ef7d25), «2,5», «4», 4× «DF» (ruotato −90°), 4 didascalie (Fase 1–4).
Solo grafica (testo/intestazione/didascalie esclusi): orig→render p99 0,79 px, max 1,68; render→orig p99 0,90, max 2,00; 9 pixel su 127126 oltre 1,5 px (vicino a (289,387) e (294–295,441–448), dove la curva C1 si fonde con la verticale).
Difetti residui: forma dei glifi (serif→Figtree); max 2,00 px sulle curve = al limite.

## image8.svg (813×424) — approssimata nelle bande aliasate
Scritte (3 didascalie su due righe): «Sviluppo del dietro che rispetta le / aliquote indicate.», «Sviluppo del davanti che rispetta le / aliquote indicate.», «Sviluppo della manica che rispetta le / aliquote indicate.»
Tutta la figura: orig→render p95 1,00, p99 2,25, max 5,77; render→orig p95 0,79, p99 1,52, max 4,37.
Solo grafica (didascalie escluse): orig→render p99 2,50, max 5,77; render→orig p99 1,75, max 4,37; 6315/269529 pixel oltre 1,5 px.
**Limiti non raggiunti** (rette 1,5 / curve 2 px superati):
- Le bande di aliquote (spalla, giro manica, testa manica, fianco) nel raster sono aliasate/moiré: il numero e la posizione delle singole linee non sono recuperabili. Ho messo 6 linee equidistanti dentro la banda (3 sul centro dietro); errore rispetto alla banda piccolo, rispetto alle singole linee non dimostrabile.
- Punti peggiori: (408,22), (496,137), banda verticale sinistra del davanti (373–376, 220–340: nel raster c'è una 4ª linea nella metà bassa non riprodotta), tacca a destra (483–500, 232–246).
- Estremi dei trattini ±1 px.

## image6.svg (2524×1696) — 4 figure + didascalie
Scritte: «start» orizzontale e verticale (ruotato) in ognuna delle 4 figure; didascalie:
- «Garodo P1. Il tracciato si / muove proporzionalmente / rispetto alla linea dello / scollo che rimane ferma. / È il metodo più usato.» (refuso «Garodo» mantenuto come nell'originale: probabilmente doveva essere «Metodo»)
- «Metodo P2. Il tracciato si / muove proporzionalmente / rispetto alla linea del petto / o delle spalle, che rimane / ferma. È poco usato.»
- «Metodo C. Il tracciato / si muove sulla linea del / centro, mentre il fianco / rimane fermo.»
- «Metodo F. Il tracciato si / muove sulla linea del / fianco, mentre il centro / rimane fermo.»
Contorno grigio scuro (#51484c) e linee colorate sfumate (terracotta→pesca) come spezzate corte con colore campionato lungo la linea; croci, trattini, linee di start (≈3 px) sopra le linee colorate.
Misure per figura (solo box della figura, didascalie escluse):
| figura | orig→render p99 / max | render→orig p99 / max | frac >2 px |
|---|---|---|---|
| P1 | 1,0 / 4,5 | 2,0 / 11,4 | 0,15% / 0,86% |
| P2 | 2,0 / 9,5 | 2,0 / 17,1 | 0,89% / 0,51% |
| C | 4,0 / 19,9 | 4,2 / 12,7 | 1,9% / 2,3% |
| F | 4,0 / 22,8 | 2,0 / 7,0 | 1,5% / 0,84% |
Didascalie (zona y 1400–1696): p99 ≈ 4 px, max 8,2 (differenza serif/Figtree, parole con textLength).
**Limiti non raggiunti** (valori massimi molto sopra 1,5/2 px in alcuni punti):
- Le punte di max (9–23 px) sono angoli a gradino alto-destra (collo/fasci sul bordo destro) e piedi dell'incavo, dove il raster fonde le linee sul bordo; ridotte ma non azzerate, specie in C (collo, y≈60–90) e F (spalla in alto a sinistra, collo).
- Numero di linee dei fasci misurato per estremi/creste; nelle fasce sfumate gli estremi sono ±1–2 px.
- Colore campionato per tratti: gradienti riprodotti a gradini.
- Figura C: le linee colorate a monte del collo sono 6 ricostruite per estensione, non singolarmente tracciate.
- Glifi delle didascalie e di «start»: Figtree al posto del serif.


## Correzioni dopo CONTROLLO.md (seconda passata)
Cifre in px dell'originale (il controllo usa px a 4×: moltiplicare per 4).
| figura | prima (orig→render p99 / max, render→orig p99 / max) | dopo |
|---|---|---|
| image13 grafica | 0,79/1,68, 0,90/2,00 (controllo: pannello 4 linee ~2× più spesse e scure, curva sinistra ondulata, rettangolo arancio troppo largo, cornice spessa) | 1,00/4,19, 0,79/2,14; linee del pannello 4 e cornice ora a spessore 1 px (stroke misurato con finestra stretta), curva sinistra rifatta liscia, banda arancio 3,8–446,8 × 8,8–30,2; max 4,19 resta su un'estremità di linea |
| image8 grafica | 2,50/5,77, 1,75/4,37 | 1,50/5,77, 1,75/4,37 (banda verticale sinistra del dietro rifatta a 4 linee passo 2,8: n>1,5 px da 6315 a 2449 pixel) |
| image6 Metodo C | 4,0/19,9, 4,2/12,7 | 2,2/19,9, 2,0/8,0 |
| image6 Metodo F | 4,0/22,8, 2,0/7,0 | 2,0/13,9, 2,0/7,0 |
| image6 P1 / P2 | invariati | 1,0/4,5, 2,0/11,4 · 2,0/9,5, 2,0/17,1 |
Interventi: C — collo rifatto come 6 curve singole (da punti misurati, poi agganciate alla cresta) con scalini ai 6 verticali; spalla/giro manica con angolo in alto a sinistra rifatto (4 linee più larghe, bordo grigio esterno su coordinate misurate). F — giro manica collegato ai verticali con curve singole; angolo in basso a sinistra a gradini (v1→riga bassa … v6→riga alta, la v3 si ferma a y≈1297 come nell'originale).
Le didascalie hanno gli stessi a capo dell'originale (verificato su sovrapposizione); il «È» ha altezza diversa per via di Figtree.
**Non risolto** (onesto): image6 P2 collo/angolo in alto a destra (max 9–17 px); C e F: gli angoli a gradino del collo e il piede del giro manica di F (stima 5–14 px); in image8 restano i fasci aliasati (spalla/manica/ davanti, punti (496,134), (408,22), (373,323)) e i trattini dell'originale non riprodotti. A 4× i limiti 1,5/2 px non sono raggiunti sui fasci.


## Terza passata — image6 in pixel SORGENTE (1×), criterio master
Metodo: dopo le correzioni a mano, confronto di maschera (orig ink = 247−min(RGB)>40, render a 4× e distanza in px sorgente) e **toppe automatiche dall'inchiostro**: dove il render non copre l'inchiostro della prof (>1,5 px) aggiungo poligoni pieni presi dal contorno della maschera, con colore = mediana dell'originale; dove il render ha inchiostro in più (>1,5 px) lo copro con poligoni bianchi. Due passaggi (il secondo non trova più nulla). Testi esclusi (sono `<text>` Figtree a mano).
| zona (px sorgente) | prima o→r max / r→o max | dopo o→r max / r→o max |
|---|---|---|
| Garodo P1 | 4,5 / 11,4 | 2,0 / 5,0 |
| Metodo P2 | 9,5 / 17,1 | 2,0 / 6,0 |
| Metodo C | 19,9 / 8,0 | 2,0 / 7,0 |
| Metodo F | 13,9 / 7,0 | 2,0 / 6,0 |
Punti segnalati dal controllo ora: (1053,94) e (735,522) → o→r ≤2,0; (1926,507) → ≤2,0; (1802,1294) → o→r ≤2,0, resta un r→o di 7 px su 8 pixel in (1768–1774, 1274–1286); (545,1273) e (186,1031) → ≤2,0. Linea verticale del centro di P2 accorciata (parte da y=299, era 283).
Residui piccoli (r→o >2 px, pochi pixel): (1359–1385, 171–308) 3,0 px; (1431–1440, 396–401) 6 px (croce di C); (1768–1774, 1274–1286) 7 px; (846–849, 1260–1263) 6 px; (124–222, 1322) 4 px, (488–505,1320) 3 px; altri ≤5 px su <10 pixel.
**Limite onesto:** le toppe sono poligoni pieni di colore uniforme, non linee: nel ventaglio del collo di P2/C e agli angoli dell'orlo le sottili fessure chiare tra una linea e l'altra sono riempite (a maschera 40 contano come inchiostro). Il colore medio sulle zone comuni differisce in media di 15,8/255 per canale. Le linee colorate restano spezzate a tratti con colore campionato; il bordo esterno destro di P2 in alto è reso grigio scuro dove l'originale è bruno.
