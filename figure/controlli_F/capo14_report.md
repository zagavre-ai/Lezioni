# Controllo capo14 (Pantaloncini con pannello a portafoglio)
Metodo: render Chromium 4×, originale ingrandito 4× bicubica, tessere affiancate (fig1: 10 tessere, fig2: 4 tessere), misura con scheletro + distance transform (fig1) e distanza tra contorni dell'inchiostro (fig2). Tessere in /tmp/claude-0/s/789085504620/scratchpad/check/capo14/ (t*.png, u*.png).

## FIGURA 1 – capo14_fig1.svg (466×602): NON conforme (difetti gravi)
Misure (solo disegno, y 45–515, testi esclusi): scheletro originale entro 1,5 px dall'SVG = 99,7 %; ma scheletro SVG entro 1,5 px dall'originale = 93,9 % (6 % di tratto SVG inventato/fuori posto, max 29,9 px). Spessore medio tratto: originale 2,04 px, SVG 2,55 px (+25 %), tratto SVG irregolare (ingrossamenti, nodi).
Per zone: Plat davanti 99,0 % / 98,3 %; Plat dietro 99,9 % / 99,6 %; Rappresentazione 99,9 % / 100 % — la media nasconde difetti locali su tratti sottili (sotto).

### Difetti
1. GRAVE – Plat davanti, lembo del pannello a portafoglio, tratto dal bordo inferiore (≈x110,y265) fino al risvolto (≈x118,y232): nell'originale è una curva continua; nell'SVG è tratteggiata/interrotta (3-4 spezzoni con vuoti) e rimane un grumo nero a ≈(100-108,262-266). Scarto fino a 5,4 px. Zone (110,230–250), (120,180).
2. GRAVE – Plat davanti, stessa zona: la curva di risvolto del lembo (≈x100-125,y215-235) è deformata (punta e ricciolo diversi dall'originale).
3. GRAVE – Plat davanti, tasca (≈x48-95,y125-170): il fondo della tasca ha un vuoto nell'arco in basso a sinistra (≈x51,y168); linea orizzontale interna/arco non chiuso. Scostamento >2 px sul contorno.
4. GRAVE – Rappresentazione dei volumi, lembo rosso (≈x335-360,y150-205): nell'originale linea rossa continua e chiusa; nell'SVG tratteggiata a tratti con vuoti e il ricciolo interno nero (≈x350-355,y170-180) è deformato/ingrossato. Anche l'orlo inferiore rosso (y≈210) ha puntini/grumi (≈x265,y210; x315; x370) e piccole interruzioni delle linee nere sotto di esso (≈x290-345,y211).
5. GRAVE – Rappresentazione, parte alta: la vita rossa ha righette/pieghe con code storte (≈x305-390,y75-100) e un tratto rosso doppio spesso verticale (≈x352,y85-155, spessore ~6 px vs 3) che nell'originale è una linea sottile; punta del cordino (≈x398-405,y55-62) deformata, ingrossata. Pallino nero inventato a sinistra (≈x259,y119) e segmento verticale spurio nel taschino (≈x287,y114-118).
6. GRAVE – Plat dietro, grinze del fondo (≈x92-170,y480-505): una curva a sinistra (≈x92-105,y485-495) spezzata in 3 pezzi con vuoti; altra curva a destra con tratto staccato a (≈x135,y490).
7. LIEVE – Plat davanti: cinturino: due barre verticali ispessite (≈x74,y95-125 e x350... vedi tessera t3), pieghe sotto il cinturino con code diverse (due tratti ravvicinati in più a ≈x70,y100 e ≈x142-148,y100).
8. LIEVE – Gambe/figura (≈x338-352, y255-330 e y395-500): linea mediana ingrossata (≈6 px vs 2-3) con nodi neri a (≈x338,y323), (≈x351,y302-312); ovali interni ai polpacci diversi (ovale doppio a y 395-480 con maglie nell'SVG, originale un fuso sottile). Chiazze nere a ≈(333,320) e ai piedi (≈x300,y410; x362,y505).
9. LIEVE – Tratto generale più spesso del 25 % e con spessore variabile (es. fianco sinistro davanti ≈x45-60,y100-140 con ingrossamento).
10. LIEVE – Colori: rosso OK (≈#e30613 simile), testi verde acqua OK.

### Scritte fig1 (originale → SVG)
- «Plat» → OK (pos. x7,y20 ok, dimensione ok)
- «Rappresentazione» / «dei volumi» (2 righe, a capo identico) → OK
- «DAVANTI» → OK (leggermente più alto/grande: SVG font 9.7, cap-height maggiore di ~1-2 px; posizione ≈ entro 2 px)
- «DIETRO» → OK
- «Valore della vestibilità:» / «v.v. 0° (indicativa, essa va» / «messa in relazione al tipo» / «di tessuto scelto)» → OK (4 righe, punteggiatura, ° presenti). Carattere serif→sans (ammesso). Grandezza OK, posizione entro ~2 px.
- Riga verticale divisoria teal a x≈233 → presente.
Nessuna scritta mancante o in più.

## FIGURA 2 – capo14_fig2.svg (621×530): scritte OK, forme quasi OK, 5 difetti
Misure (distanza tra inchiostri): davanti, tasca, pannello: 100 % entro 1,5 px (max 1,0/1,0/1,3 px). Mappa a sinistra: 98,2 % dei pixel originali entro 1,5 px; punte peggiori 16,8 px (vuoti, difetti 1-2). Tratto SVG verso originale: 100 %. Mappa tracciata con righe ~1 px, spessore OK.

### Difetti
1. GRAVE – Mappa, tasca E-F: arco del fondo con 2 vuoti (≈x65,y100 e ≈x131,y101): nell'originale curva continua da (59,92) a (133,95). Scarto fino a ~10 px (assenza).
2. GRAVE – Mappa, curva C→D (≈x197-210,y160-175): interrotta; nell'originale continua e liscia (vuoto ≈ 8 px).
3. GRAVE – Mappa, margine sinistro B-B1 (≈x21-26,y90-110 e y138-145): curva B-… doppiata con tratto trasversale spurio a (≈x24,y101); la tacca sul lato sinistro (≈x20,y138-146) ha forma diversa (nell'originale è un intaglio rettangolare netto, nell'SVG obliquo/arrotondato). Stessa tacca anche in Sagoma del pannello (≈x374,y384-392, forma obliqua) e in Sagoma del davanti (≈x373,y140).
4. LIEVE – Sagoma del davanti: manca la linea tratteggiata bianca sottile interna (da ≈(408,19) a ≈(381,139), parallela al lato sinistro); nell'SVG assente. Curva dell'inforcatura (≈x538-570,y140-185) resa a segmenti poligonali (sfaccettata) invece che liscia; smussetto spurio in alto a destra (≈x541,y24-25).
5. LIEVE – Sagoma della tasca: fondo arrotondato poligonale/sfaccettato (≈x218-252,y400-415 e x290-300), angolo in alto a sinistra con tratto in più; Sagoma del pannello: spigoli bianchi/estremi leggermente smussati (≈x382,y283; x602,y289).
6. LIEVE – DF (3 volte): rotazione −90° OK, posizione entro 2 px; carattere sans (ammesso); grandezza simile.

### Scritte fig2 (originale → SVG)
Azzurre: B1, A, A1, E, F, D1 → OK (colore OK). Grigie: B, C, D → OK. Didascalia 3 righe «Mappa di trasformazione per ottenere / il motivo a portafoglio e la posizione / della tasca a toppa» → OK (a capo e centratura identici). «Sagoma del davanti» → OK. «Sagoma della tasca / a toppa» → OK. «Sagoma del pannello a portafoglio» → OK. «DF» ×3 → OK. Nessuna scritta mancante o in più.

## Cosa serve per correggere
- Fig1: ritracciare a mano con path pulite i tratti 1-6 (lembo davanti, lembo rosso, tasca, grinze dietro), chiudendo i vuoti; ridurre lo spessore a ≈2 px uniforme (rosso ≈2,5-3); rimuovere i grumi e i punti spuri elencati (259,119; 287,114-118; 338,323); semplificare le linee mediane delle gambe (spessore 2-3 px) e gli ovali dei polpacci.
- Fig2: chiudere i vuoti di tasca E-F e curva C-D, rifare le tacche rettangolari (4 px circa), sistemare il margine B-B1, aggiungere la linea bianca tratteggiata nel davanti, lisciare le curve con Bézier.

## NON verificato
Colore dei riempimenti/rosso solo a vista (non misurato); non ho misurato scarti puntuali delle curve oltre 2 px fuori dalle zone citate; coordinate dei difetti sono stime da tessera (±3 px).
