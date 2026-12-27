# Controllo indipendente image17.svg (viewBox 3196x1312) — verdetto: NON CONFORME (§8)

Controllore diverso dal disegnatore. Render playwright in ctl17/render.png (3196x1312), confronto a pieni pixel/ritagli 2x (ctl17/c_*.png, stack.png), metriche in ctl17/m.py.
`grep -c -E '<image|base64' image17.svg` = 0 → nessun raster incorporato (OK, controllo concluso). Scritte: nell'originale non ce ne sono, nessuna aggiunta (OK).

## Metriche inchiostro (inchiostro = pixel scuri/saturi; tolleranza 2/4/8 px)
| elemento | orig→SVG 2/4/8 px | SVG→orig 2/4/8 px | area inchiostro SVG/orig |
|---|---|---|---|
| figura 1 | 56/67/82 % | 49/58/72 % | 1,01 |
| figura 2 | 48/62/80 % | 52/62/78 % | 0,72 |
| cilindro alto | 62/69/78 % | 62/71/82 % | 1,33 |
| figura 4 | 69/77/87 % | 54/63/74 % | 1,35 |
| cilindro basso (in fig. 4) | 82/89/96 % | 58/71/84 % | 1,86 |

Criterio rette ≤1,5 px / curve ≤2 px: **non rispettato** da nessun elemento (meno dell'~60 % dell'inchiostro entro 2 px, in tutti i casi).

## Scarto colore medio (3x3 zone, max canale, 0-255; scarto globale RGB orig−SVG)
- fig1: zone 1,9–7,6; globale (−0,1, +1,7, +2,7) → fedele.
- fig2: zone fino a 17,7 (centro e basso: ombre verdi/rosa dell'originale, qui più chiare/gialle); globale (−5,−5,−3).
- cilindro alto: zone fino a 16,3 (centro); globale (−8,−6,−5) (SVG più chiaro/neutro, retino a quadretti non presente nell'originale).
- fig4: zone fino a 14,2 (testa/capelli: castano vs. castano scuro); globale (−5,−3,−1).
- cilindro basso: zone fino a 18,8; globale (−12,−8,−6) (interno e parete dell'originale più scuri e più caldi).

## Difetti per elemento
**Figura 1** (migliore). Sagoma e posa simili; braccia/spalle entro ~10 px. Difetti: testa con volto/profilo diverso (naso/mento disegnati ~10–15 px più in basso e a destra), capelli resi come treccia grigio-scura a poligoni invece di ricci castani a onde (zona capelli, fino a ~30 px di scarto); chiazze rosa/verdi sull'orlo del vestito inventate; ornamento rosso a palline laterale presente ma più grosso.
**Figura 2**. Inchiostro solo 0,72 dell'originale: mancano le pieghe fitte del drappeggio centrale e le ombre. Testa/capelli come sopra (capelli grigi, non castani); mano destra e panneggio a sinistra spostati di ~15–25 px; il lembo inferiore sinistro del panneggio ha profilo diverso (fino a ~30 px); zona verde con alone giallo esterno non presente nell'originale.
**Cilindro alto**. Bordo superiore: ellisse in cima a y≈52 px contro y≈69–82 nell'originale (scarto ~17–30 px); bordo inferiore y≈1196 contro 1205 (~9 px). Pareti laterali x=1602/2046 corrette (≤2 px). Ornamento rosso: meandro greco regolare e pieno invece del ricamo fitto/irregolare a filo; fascia superiore interna più alta e più spessa; sul cilindro compare un retino a quadretti assente nell'originale; ombra sotto il fondo non presente nell'originale. Interno e luminosità più chiari (scarto colore fino a 16).
**Figura 4**. Testa: capo calvo con cresta rossa a pettine e coda di cavallo castano chiaro a poligoni, orientata verso l'alto; nell'originale fascia rossa sottile e capelli a ricci scuri che scendono dietro la nuca (scarto fino a ~40 px; colore chiaramente diverso). Collo e viso diversi. Braccia: nell'originale tronchi lisci e snodi sottili ad altezza y≈ 330–350; nel disegno braccia più larghe con giunti a fascetta e posizione spostata di ~10–20 px. Corpetto: forma e orlo ornato diversi (ornamento a greca troppo grande e più basso, ~25 px). Gonna: base del drappeggio a V invece dell'orlo a pieghe scampanato dell'originale; mancano le pieghe verticali. Piedi/base: elemento marrone (zoccolo) assente nell'originale.
**Cilindro basso**. Posizione e dimensioni complessive ~entro 10 px, ma l'originale ha interno ben visibile e greca lungo il bordo inferiore su due righe, il disegno ha greca singola molto più spessa (inchiostro ×1,86); colore più chiaro/neutro (scarto globale −12).

## Sintesi
Difetti residui sostanziali: **tutti e quattro gli elementi superano di molto le soglie 1,5 px / 2 px**; più gravi testa e capelli di fig. 1, 2 e 4 (resa stilizzata/colori diversi) e ornamento dei cilindri e di fig. 4 (greca "pulita" invece del ricamo). Colori medi globali fedeli entro ~5–12 livelli, locali fino a ~19. Verdetto: **da correggere, non consegnabile**. Limiti del controllo: confronto automatico su soglia di inchiostro (non su singole curve vettoriali) + ispezione visiva dei ritagli di testa fig. 4 e bordo cilindro; fig. 1 e 2 giudicate in modo prevalentemente visivo sul confronto a metà risoluzione.
