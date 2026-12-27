# Controllo indipendente tracciati image15 / image16 / image17 (revisore diverso da chi ha disegnato)

Metodo: render Chromium a dimensione piena in `ctlG/` (3416×1248, 2350×1824, 3196×1312; 1 unità SVG = 1 px sorgente). Misure con mio codice `ctlG/meas.py` (risultati in `ctlG/meas.json`): distanza euclidea tra inchiostro originale e disegno, soglia luminanza<110 e soglia adattiva gaussiana (blocco 41, C 12). Ritagli 3× affiancati (originale | SVG) in `ctlG/crop_*.png`. `grep -c '<image|base64'` = **0** nei tre SVG (OK, controllo completato).

## Misure (% inchiostro entro 1,5 px / 2 px)
Colonne: orig→svg = inchiostro originale coperto dal disegno; svg→orig = inchiostro del disegno che c'è nell'originale. «lum» = luminanza<110; «ad» = soglia adattiva. Colore = scarto medio RGB tra medie delle 9 celle 3×3 (medio/max, su 255).

| zona | orig→svg lum 1,5/2 | svg→orig lum 1,5/2 | orig→svg ad 1,5/2 | svg→orig ad 1,5/2 | colore 3×3 |
|---|---|---|---|---|---|
| 15 intera | 99,7/99,7 | 96,8/97,7 | 61,9/65,3 | 76,4/78,7 | 1,9/4,1 |
| 15 Dis. 2 | 99,6/99,7 | 96,6/97,8 | 73,0/76,7 | 83,1/85,9 | 1,2/4,2 |
| 15 Dis. 3 | 99,7/99,8 | 96,9/97,6 | **55,6/58,8** | 72,1/74,1 | **4,7/8,2** |
| 16 intera | 98,3/99,0 | 99,0/99,4 | 86,1/87,4 | 96,0/96,8 | 1,1/2,8 |
| 16 rettangoli | 97,3/98,3 | 98,5/99,1 | 84,1/85,5 | 94,8/95,6 | 1,7/4,3 |
| 16 testo | 95,7/99,3 | 94,9/97,9 | 96,3/98,8 | 96,4/98,5 | 1,1/2,9 |
| 16 capo | 99,8/99,8 | 99,7/99,8 | 87,9/89,0 | 97,4/98,0 | **8,0/21,9** |
| 16 maniche | 98,5/98,9 | 99,7/99,7 | 82,4/84,1 | 95,0/95,4 | **5,8/18,4** |
| 16 orlo | 99,5/99,8 | 99,6/99,6 | 83,1/83,7 | 98,0/98,7 | 7,1/9,9 |
| 16 scarpe | 99,9/99,9 | 100/100 | 89,3/90,2 | 99,8/99,9 | 1,7/4,8 |
| 17 intera | 99,6/99,7 | 99,5/99,7 | 92,1/94,4 | 94,3/96,5 | 1,0/1,7 |
| 17 figura 1 | 99,6/99,7 | 99,4/99,6 | 94,0/96,1 | 93,4/95,9 | 1,4/2,8 |
| 17 figura 2 | 99,7/99,7 | 99,3/99,6 | 95,3/96,7 | 93,5/96,0 | 2,0/3,4 |
| 17 cilindro alto | 99,8/99,9 | 99,8/100 | 89,4/94,4 | 98,1/98,6 | 0,8/1,3 |
| 17 figura 4 | 99,5/99,6 | 99,6/99,8 | 82,5/85,7 | 96,7/97,9 | 0,5/1,3 |
| 17 cilindro basso | 99,8/99,9 | 99,9/100 | 88,0/91,0 | 98,0/98,7 | 0,8/1,5 |

Le soglie `lum<110` passano ovunque (≥95,7 %, quasi sempre ≥98 %): i **contorni scuri** sono dentro tolleranza. La soglia adattiva (che vede anche tratti chiari/medi, pieghe, tessitura, ombreggiature a tratteggio) mostra che molto inchiostro medio-chiaro dell'originale **non è stato ricalcato**: 55–89 % in image15/16, 82–95 % in image17. Soglie 110 da sole non provano la fedeltà dei tratti non neri.

Scritte (bbox inchiostro orig vs SVG, px sorgente):
- «Dis. 2»: (153,1151,234,1174) vs (153,1149,233,1174) → scarto ≤2 px in alto, ≤1 px a destra. Piccolo residuo.
- «Dis. 3»: (3217,1180,3299,1204) vs (3217,1179,3297,1204) → ≤2 px. Piccolo residuo.
- «Dis. 4»: (1932,1576,2062,1613) vs (1933,1576,2063,1613) → 1 px. OK.
Testo vero, identico nel contenuto (verificato a vista).

## Difetti per zona

### image15 (Dis. 2, Dis. 3) — **BLOCCANTE**
- **Capelli e volto (entrambi i disegni):** capelli posterizzati con grigi piatti e riflessi cilindrici a gradiente «metallico» non presenti nell'originale; il volto è ridisegnato con tratti diversi (naso, occhi, bocca spostati, aspetto diverso). Entità: ben oltre 2 px, difetto visivo evidente a 4×. Fascia rossa a macchie.
- **Dis. 3, abito (pieghe):** le linee di piega sono spezzate in tratteggi/puntini (righe verticali a trattini, puntini isolati), le sfumature morbide sostituite da fasce verticali piatte a bande; il drappeggio con ombre a macchia scure (zona cintura/«pinze») è reso con grumi grigi irregolari. Adaptive 55,6 % e colore 4,7/8,2: la zona più lontana dall'originale.
- **Dis. 3, cilindro:** bordo ellisse con tratto spezzato/«a corna» e sdoppiato a tratti (≈2–4 px di sbavatura); interno più scuro e senza tessitura; resto cilindro quasi bianco, tessitura persa (colore ok in media).
- **Dis. 3:** mano/avambraccio sinistro: l'inchiostro è presente ma sfumatura bianca/rosa a stacchi e un rettangolo di campitura (a sinistra del polso) con spigolo netto non presente nell'originale.
- **Dis. 2:** contorni ok; pieghe verticali dell'abito meno numerose dell'originale; tessitura del telo persa (accettabile come ombra). Piccolo residuo.
- Righello tratteggiato del telo Dis. 2: presente, ma con interruzioni (piccolo residuo).

### image16 — nel complesso **entro tolleranza sui contorni; residui visivi piccoli/medi**
- Rette e curve scure: 97,3–100 % entro 1,5 px; testo «Dis. 4» a 1 px. OK sui contorni.
- **Capelli:** i capelli sono diventati quasi neri a blocchi, con perdita dei fili grigi e dei riflessi (colore 3×3: 8,0 medio, 21,9 max). Difetto visivo (posterizzazione), non di posizione: **non bloccante ma sensibile**; una zona grigia «alone» attorno alla nuca/sotto i capelli (fuori contorno di ≈3–6 px). Fascia rossa ok.
- **Maniche:** ombreggiature rese come macchie ovali sfumate («nuvolette») al posto delle pieghe dell'originale (max 18,4); contorni corretti. Un tratto verticale sottile in più al centro della manica (~1 px largo).
- **Pieghe del corpo:** molti tratti sottili spezzati in trattini (es. linee verticali a 3–4 segmenti nel tratto sinistro) e ombre a nuvola più larghe/lontane dall'originale; adaptive 82–86 %.
- **Orlo:** contorni giusti (99,5 %); macchia nera in più vicino alla piega sinistra dell'orlo (≈10×8 px, assente nell'originale); ombre interne più piatte.
- **Scarpe:** ok (99,9 %).
- **Rettangoli:** ok; tratteggio in alto ha qualche interruzione in più (piccolo residuo).

### image17 — contorni ok; **BLOCCANTE per aspetto (posterizzazione)**
- Le misure su luminanza<110 sono ottime (≥99,3 %), ma l'immagine non è un tracciato a linea: è una quantizzazione a macchie.
- **Figura 1, 2 (capelli, volti, mani, pieghe):** capelli a blocchi di 3–4 toni con alone grigio chiaro attorno al profilo (≈3–6 px), perdita dei fili; volti con isole bianche/rosa a curve di livello («mappa topografica»), mento/collo con bande; mano con macchie rosa e bianche; pieghe dell'abito come campiture piatte a bande, alcune linee interrotte. Colore ok in media (1,4–2,0) ma **aspetto posterizzato evidente**.
- **Cilindro alto:** contorni e greca presenti; greca leggermente ispessita e con bordi frastagliati (±1–2 px), una zona rossa-rosa meno chiara dell'originale. Corpo del cilindro a chiazze grigie/beige che non esistono nell'originale (ombreggiatura a bande con confini netti). Residuo medio.
- **Figura 4:** braccio-manichino a bande di colore con riflessi rosa/grigi irregolari; il cilindro piccolo ha chiazze a confini netti invece del degradé liscio. Greca: ok come disegno, bordi un po' sbavati (≤2 px) e a tratti più larga (~1–2 px) — **piccolo residuo**.
- **Cilindro basso:** contorno ok (99,8 %); campiture a chiazze come sopra.
- Alone chiaro attorno alle figure (sfondo grigio più chiaro a macchie, «tracce» del tracciato dello sfondo: è visibile in alto a sinistra della figura 2). Piccolo/medio residuo.
- Peso SVG 7,3 MB (grande, ma si renderizza in pochi secondi).

## Verdetto
- **Contorni scuri (lum<110) e scritte «Dis. 2/3/4»: entro tolleranza 1,5/2 px** (≥95,7 % ovunque; testo ≤2 px).
- **Non OK nel complesso**: sono tracciati con riempimenti posterizzati e non ridisegni fedeli a linea centrale. Il criterio «tutta la figura entro 1,5/2 px» non è dimostrato: la soglia adattiva lascia 55–95 % e a 4× si vedono difetti.
- **Bloccanti:** image15 (capelli/volto ridisegnati diversi, pieghe Dis. 3 spezzate a trattini, bordo cilindro spezzato), image17 (posterizzazione di volti, capelli, pieghe e sfondo con aloni).
- **Piccoli residui:** image16 (capelli neri a blocchi, macchia nera all'orlo, ombre manica a nuvola, pieghe sottili a trattini), scritte spostate ≤2 px, greche ±1–2 px.
- Controllo arrivato in fondo su tutte le zone richieste; non verificate le animazioni né la resa in PDF/PPTX (solo render Chromium).
