# Controllo finale 4 · agente separato (non ha disegnato né tracciato)
Render Chromium a dimensione piena (1 unità SVG = 1 px sorgente) in `ctlH/r15..r18.png`; codice di misura mio: `ctlH/meas.py`, `ctlH/txt.py`, `ctlH/crop.py`. SVG e generatori non modificati. `grep -c '<image|base64'` = 0 su tutte e quattro. Controllo arrivato in fondo su tutte le zone richieste; i ritagli 4× (2×–4×) li ho guardati per capelli, volti, mani, pieghe, greche, spirali, titoli.

## Misure (% inchiostro entro 1,5 / 2 px; O→S = originale verso SVG, S→O = viceversa)
Colonne: lum<110 O→S | S→O ; adattiva (blur σ=8, d>25) O→S | S→O ; colore 3×3 medio/max (diff. RGB media)
| Zona | lum<110 O→S | lum<110 S→O | adatt. O→S | adatt. S→O | colore 3×3 |
|---|---|---|---|---|---|
| 15 Dis. 2 | 99,7 / 99,8 | 97,2 / 98,3 | 98,0 / 98,7 | 87,4 / 89,4 | 4,8 / 9,4 |
| 15 Dis. 3 | 99,8 / 99,9 | 98,4 / 99,1 | 97,8 / 98,3 | 87,5 / 89,9 | 11,8 / 21,4 |
| 16 intera | 98,3 / 99,0 | 99,0 / 99,4 | 91,9 / 93,0 | 97,2 / 98,0 | 4,0 / 12,0 |
| 16 rettangoli | 97,2 / 98,3 | 98,5 / 99,1 | 91,1 / 92,4 | 96,7 / 97,4 | 6,5 / 14,3 |
| 16 testo Dis. 4 | 95,7 / 99,3 | 94,9 / 97,9 | 96,5 / 98,7 | 96,2 / 98,3 | 2,4 / 12,7 |
| 16 capo | 99,7 / 99,7 | 99,7 / 99,8 | 89,8 / 90,8 | 97,8 / 98,3 | 14,0 / 21,9 |
| 16 maniche | 98,4 / 98,9 | 99,7 / 99,7 | 90,2 / 91,6 | 97,4 / 97,7 | 16,8 / 27,3 |
| 16 orlo | 99,7 / 99,8 | 99,6 / 99,7 | 94,0 / 94,3 | 97,5 / 98,1 | 14,6 / 20,1 |
| 16 scarpe | 99,9 / 99,9 | 100 / 100 | 91,8 / 92,7 | 100 / 100 | 9,3 / 21,6 |
| 17 figura 1 | 99,3 / 99,4 | 99,7 / 99,8 | 99,5 / 99,6 | 99,4 / 99,7 | 3,1 / 4,6 |
| 17 figura 2 | 99,4 / 99,5 | 99,6 / 99,9 | 99,5 / 99,6 | 99,2 / 99,7 | 4,1 / 7,1 |
| 17 cilindro alto | 99,7 / 99,8 | 100 / 100 | 99,9 / 99,9 | 100 / 100 | 3,1 / 4,0 |
| 17 figura 4 | 99,3 / 99,4 | 99,7 / 99,8 | 96,7 / 97,6 | 99,8 / 99,9 | 3,2 / 5,0 |
| 17 cilindro basso | 99,7 / 99,8 | 100 / 100 | 99,3 / 99,5 | 99,9 / 100 | 3,6 / 5,9 |
| 18 A meandri | 99,1 / 99,8 | 99,9 / 100 | 98,8 / 99,7 | 99,6 / 99,9 | 8,4 / 11,6 |
| 18 B cerchi | 98,6 / 98,8 | 97,1 / 98,1 | 98,6 / 99,2 | 97,5 / 98,5 | 4,6 / 9,3 |
| 18 C spirali | 98,4 / 98,6 | 98,7 / 98,9 | 98,7 / 99,0 | 98,3 / 98,7 | 4,9 / 7,4 |
| 18 titolo A | 99,5 / 99,8 | 99,6 / 99,9 | 98,4 / 99,7 | 99,0 / 99,9 | 8,6 / 17,2 |
| 18 titolo B | 99,7 / 99,9 | 99,6 / 99,9 | 98,9 / 99,8 | 99,1 / 99,9 | 8,0 / 11,8 |
| 18 titolo C | 99,1 / 99,2 | **83,7 / 85,6** | 92,7 / 95,0 | 94,7 / 97,2 | 10,1 / 19,3 |

Zone usate (px sorgente, x0,y0,x1,y1) sono in `ctlH/meas.py`.

## Scritte (bbox e lettere, SVG − originale, px)
- Dis. 2: x 0/0, y −2/+1; lettere: scarto ≤1 in x, ≤2 in y. Dis. 3: sinistra −1, destra −3, y −1/+1; lettere ≤2 (sx) /3 (dx), y ≤2. Dis. 4: ≤1 su tutti i lati; lettere ≤3 x, ≤1 y. Tutte e tre presenti e identiche nel testo.
- Titolo A: bbox 0/0/0/0, lettere ≤2. Titolo B riga 1: ≤1; riga 2: ≤1; lettere ≤2. Titolo C: bbox ≤1, ma 35 segmenti nell'originale contro 30 nell'SVG (vedi residuo).
- Nessuna lettera mancante nei tre titoli; testo vero.

## Verdetto per immagine
### image15 — **BLOCCANTE**
- **Capelli (entrambi i disegni):** nell'originale sono fili grigi/neri con riflessi bianchi; nell'SVG sono grosse macchie piatte grigio medio con chiazze nere (posterizzazione evidente, «nuvole»), con code dei capelli a puntini/schegge. Zona 3×3 capo: scarto fino a 21 su 255.
- **Volti, collo, braccia:** volto a campiture piatte beige con contorni grigi spessi (2–4 px dove l'originale è sottile e marrone); collo con bordo grigio spesso; braccia con bande grigie/arancio a tratti. Il volto non è riconoscibile come lo stesso disegno (occhi/labbra ridisegnati diversi).
- **Dis. 3, cilindro:** perde tutta la tessitura del tessuto e la sfumatura interna; corpo quasi bianco (scarto colore fino a 21). Ellisse interna piatta. Appendiabiti/pieghe in alto grigi spessi.
- **Dis. 3, abito (pieghe):** linee di piega spezzate in trattini/puntini, bande verticali piatte a gradini, ombre scure come macchie ovali. Soglia adattiva S→O 87,4–87,5 %: ~10–12 % dell'inchiostro SVG è fuori tolleranza (macchie in più). Dis. 2 stesso difetto, più lieve.
- Rette e contorni scuri (lum<110): entro 1,5 px al 97,2–99,8 %, quindi in tolleranza geometrica; il difetto bloccante è visivo (fedeltà) di capelli/volti/cilindro/pieghe.
- Piccoli residui: righello tratteggiato del telo Dis. 2 con interruzioni; macchia di campitura rettangolare a sinistra del polso (Dis. 3).

### image16 — **nessun bloccante; piccoli/medi residui**
- Rette e curve scure entro 1,5 px al 97,2–100 % (O→S) e 98,5–100 % (S→O); testo «Dis. 4» entro 1 px (lettere ≤3 px sull'asse x in una lettera). Rettangoli, scarpe, orlo in tolleranza.
- **Capelli:** quasi neri a blocchi, persi i fili grigi e i riflessi bianchi dell'originale; adattiva O→S 89,8 %, colore 14,0 (max 21,9). Piccolo/medio residuo visivo, non di posizione. Leggero alone grigio attorno alla nuca (≈3–5 px).
- **Maniche:** ombre rese come «nuvolette» sfocate invece delle pieghe (colore 16,8, max 27,3; adattiva O→S 90,2 %). Contorni giusti. Piccolo/medio residuo.
- **Pieghe del corpo:** parte delle linee sottili spezzate a trattini e ombre a nuvola più larghe di ≈3–6 px (adattiva O→S 91,9 %). Piccolo residuo.
- **Orlo:** 2–3 macchie nere in più (≈8–12 px) sull'orlo dove l'originale non le ha. Piccolo residuo. Viso con ombra più piatta; caviglie con macchia bruna in più. Piccolo.

### image17 — **nessun bloccante sulla geometria; residui medi di aspetto**
- Contorni in tolleranza ovunque: lum<110 ≥99,3 % entro 1,5 px, adattiva ≥96,7 % (fig. 4 O→S 96,7/97,6, il minimo). Colore 3×3 medio 3,1–4,1.
- **Figura 4 (capelli, volto, collo):** capelli a macchie di 4–5 toni, fili fini persi; fascia rossa a campitura piatta con puntini chiari; volto/collo a campiture; **macchia rosa/magenta in più sulla spalla/braccio sinistro (≈25×30 px)** assente nell'originale. Residuo medio.
- **Figure 1 e 2:** capelli ancora a fili, buoni; volto e collo a chiazze rosa piatte, pieghe sfocate/ ispessite (grigio chiaro ≈2–4 px più largo), bordo figura grigio uniforme. Residuo medio. Alone chiaro attorno ai profili ≈3 px.
- **Cilindri:** greche presenti e leggibili, bordo leggermente più pieno (±1–2 px); corpo del cilindro a chiazze/sbavature chiare con bordi netti al posto del degradé liscio. Piccolo/medio residuo.

### image18 — **nessun bloccante; piccoli residui localizzati**
- A meandri: 99,1–99,9 % entro 1,5 px; testi e griglie rosse a posto; scarto colore ~8 (dovuto a grigi uniformi, non visibile).
- B cerchi: 97,1–98,8 % entro 1,5 px; piccole striature bianche (riflessi) dentro i cerchi grigi e piccoli cunei scuri vicino ai cerchietti (≈6–10 px): piccolo residuo.
- C spirali: 98,3–98,9 %; fregio a onde ottimo. **Residui:** (a) spirale piccola a sinistra, tratto interno diverso dall'originale (spirale chiusa nell'originale; nell'SVG tratti separati, deviazioni fino a ≈6–10 px); (b) terza spirale (rossa/oro) con interno ridisegnato diverso e una **fascia beige verticale** (≈40×130 px) in basso che nell'originale è una sfumatura più sottile; (c) tratti sfumati grigi sulla coda delle spirali a sinistra. Piccolo/medio residuo, in una zona limitata.
- Titoli: A e B identici (bbox 0–1 px, lettere ≤2 px). **Titolo C:** posizione ≤1 px; il finale «E SPIRALI» dell'originale è sfocato/degradato; l'SVG lo riproduce con «DELLE» dove la E è sottile e staccata e la S chiara e separata: scarto S→O 83,7 % (≈4000 px di inchiostro in più, perché l'SVG è più scuro dell'originale). Piccolo residuo (la scritta resta vera e leggibile).

## Riassunto
- **Bloccante:** image15 (capelli, volti, cilindro Dis. 3 e pieghe Dis. 3 non fedeli: posterizzazione, tratti spezzati, tessitura persa; adattiva S→O 87 %).
- **Medi/piccoli, non bloccanti, da scrivere nel rapporto:** image16 (capelli neri a blocchi, ombre maniche a nuvola, macchie all'orlo ≈10 px), image17 (macchia rosa ≈25×30 px fig. 4, capelli/volti fig. 4 posterizzati, cilindri a chiazze, greche ±1–2 px), image18 (spirali piccola e terza, fascia beige, titolo C finale, striature in B), scritte «Dis.» e titoli entro 1–3 px.
- Non verificato: animazioni e resa in PDF/PPTX (solo Chromium); confronto a 4× fatto su ritagli rappresentativi, non su ogni pixel della figura.
