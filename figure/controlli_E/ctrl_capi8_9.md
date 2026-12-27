# Controllo indipendente capi 8 e 9 (capo8.svg, capo9.svg, capo9_dietro.svg)
Metodo: confronto a 4x (overlay), mappa di distanza orig↔SVG (tolleranza 1,5 vb), crop a 4x, conteggio dei trattini rosa per componenti connesse, istogramma colori. Misure in px del viewBox (vb).
Nota generale: l'originale ha caratteri serif (slab); le scritte SVG sono in Figtree (sans). Contenuto lettera per lettera identico, forma dei glifi diversa (scarto glifo fino a 5–6 vb: non è difetto di posizione).

## capo8.svg (Pantaloni lunghi alla turca, p. 31) — viewBox 1846,38×1080 copre tutto (bbox orig/SVG coincidono, nessun taglio)
Difetti geometria:
1. Seconda fase, due linee di piega in basso (x≈522–531 e 575–585, y≈794–848): SVG ha un «cappio/V» a due linee che si chiudono (artefatto di vettorializzazione) che nell'originale non c'è; sotto il V la retta è spostata fino a 3,5 vb (scarto > 1,5).
2. Terza fase, due pieghe in basso (x≈1001–1019, y≈860–919; x≈1065–1083, y≈864–911): stesso artefatto V/gradino (lo «scalino» a y≈870–880 è inventato) e retta spostata fino a 4,0–4,4 vb. Difetto più grave del capo.
3. Seconda fase, in alto: linee 3 e 4 (x≈542–552 y≈98–116; x≈571–580 y≈110–124) scarto fino a 5–6 vb attorno alle forbici (tratto di linea spezzato/ritorto sotto le forbici, riga 4 con uncino a y≈118). Anche bordo alto destro (x≈640–649, y≈73–86) 4,2 vb.
4. Prima fase: in alto a destra (x≈290–299, y≈81–97) 3,3 vb (bivio verticale/diagonale con gradino); curva sinistra (x≈78–87, y≈193–207) 2,8 vb con interruzione bianca nel tratto (piccolo «spacco» a y≈200).
5. Terza fase: linea centrale in alto (x≈1037–1045, y≈95–130) 2,8 vb (SVG con inizio sdoppiato/gradino a y≈130).
6. Poligonali: i contorni curvi (fianchi, cavallo) sono spezzate a segmenti con piccoli scalini visibili a 4x; entro tolleranza, ma non «curve» pulite.
7. Spessore: SVG 1,99 vb grigio #8f8f8f, più spesso/scuro dell'originale (linee sottili chiare).
OK: forbici (4) riconoscibili, 4 posizioni giuste; tacche piccole (alto 3ª fase e sagoma: 4+2… tutte presenti; 2 tacche laterali destra sagoma e 2 in basso presenti); linea DF presente; sagoma azzurra #5cc4f1 coerente.

Scritte (originale | SVG | esito):
| Prima | Prima (x98,y998) | ok |
| fase | fase | ok |
| di trasformazione (1ª) | di + trasformazione | ok |
| Seconda fase / di trasformazione | idem | ok |
| Terza fase / di trasformazione | idem | ok |
| Sagoma del davanti | Sagoma + del + davanti | ok |
| e del dietro | e + del + dietro | ok |
| DF (bianco, verticale, ruotato -90°) | <text rotate(-90)> DF bianco | ok |
| Pantalone / 1g (bianco, 2 righe) | Pantalone, 1g | ok |
Tutte <text>, grigio #737373 per le didascalie, bianche DF/Pantalone/1g. Parole spezzate in elementi <text> separati (non un solo elemento per riga): accettabile ma non ideale. Nessuna scritta mancante o in più.

## capo9.svg (davanti) — viewBox 1165,83×1080 copre tutto
Difetti geometria:
1. Sagoma del davanti: la linea DF nell'originale parte dall'alto (y≈40, dentro la pince) e scende fino a y≈1195/… ; nell'SVG parte solo a y≈108: MANCA il tratto superiore di ≈68 vb (x≈900, y≈40–108).
2. Sagoma: pince (x≈894–903): apice nell'SVG più corto di ≈6 vb e arrotondato; lato sinistro con ondulazione ≈1,5–2 vb; scarto max 4,0 vb.
3. Mappa: pince in alto a sinistra (x≈180–200 vb, y≈50–110): lato sx della pince con gradino/«jog» di ≈2–2,5 vb dove incontra la retta B (artefatto), apice ok.
4. Trattini rosa: numero e passo OK (112 trattini SVG ↔ 112 originali, scarto centro medio 0,37 vb, max 2,7 vb su un trattino a x235,y1042). Colore SVG #ef8890 (RGB 239,136,144) più chiaro e sottile dell'originale (≈234,112,119, ≈#ea7077): scarto colore sensibile. Tacche A–A1 e C–C1 presenti.
5. Spessori grigi più spessi dell'originale (circa 1,5× i pixel scuri).
Scritte:
| Mappa / di trasformazione (2 righe) | Mappa, di, trasformazione | ok |
| Sagoma del davanti | Sagoma, del, davanti | ok |
| DF (bianco, ruotato) | DF rotate -90 bianco | ok |
| Pantalone 1h / davanti (bianco, 2 righe) | Pantalone 1h, davanti | ok |
| A (grigio) | A grigio #737373 | ok |
| A1 (azzurro) | A1 #02b7ee | ok |
| B (grigio) | B grigio | ok |
| B1 (grigio) | B1 grigio | ok |
| C1 (azzurro) | C1 azzurro | ok |
| C (grigio) | C grigio | ok |
| D (azzurro) | D azzurro | ok |
| E (azzurro) | E azzurro | ok |
Tutte <text>; posizioni entro ~2 vb (glifi diversi).

## capo9_dietro.svg (dietro + sagoma orlo) — viewBox 1165,83×1080 copre tutto (bbox coincidono)
Difetti:
1. «Pantalone 1h» (sagoma del dietro, bianco): SVG textLength 131 vb contro ≈113 vb dell'originale (+≈16%): testo troppo largo, sporge ≈7–9 vb per lato rispetto all'originale (scarto sopra tolleranza). «dietro» ok (±1,5 vb).
2. Geometria: nessuno scarto di linea sopra 2,7 vb (retta, curve, pince, DF, rettangolo orlo ok). Nessuna linea mancante/in più.
3. Trattini rosa: 135 SVG ↔ 135 originali, scarto centro medio 0,43 vb, max 1,43; colore più chiaro (stesso difetto del capo9).
4. Piccole differenze di baseline (≈1–1,5 vb) in «Mappa di trasformazione» e «dell'orlo».
Scritte:
| Mappa di trasformazione (1 riga) | Mappa, di, trasformazione | ok |
| Sagoma del dietro | Sagoma, del, dietro | ok |
| Sagoma dell'orlo / per risvolto | Sagoma, dell'orlo, per, risvolto | ok |
| A grigio, A1 azzurro, B grigio, C1 azzurro, C grigio, B1 grigio, D azzurro, E azzurro | stessi colori | ok |
| DF (sagoma dietro, bianco, ruotato) | DF rotate -90 | ok |
| DF (orlo, bianco, ruotato) | DF rotate -90 | ok |
| Pantalone 1h / dietro (bianco) | Pantalone 1h, dietro | ok (ma larghezza vedi 1) |

## Difetti residui da correggere (priorità)
1. capo9: DF mancante nel tratto alto (≈68 vb) + apice pince corto.
2. capo9_dietro: larghezza «Pantalone 1h» (-16%).
3. capo8: V/cappi e linee spostate 3,5–4,4 vb in basso (2ª e 3ª fase); uncini sotto le forbici.
4. Colore trattini rosa (#ef8890 → ≈#ea7077) e spessori grigi.
