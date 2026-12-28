# Capo 2 · Pantalone con pinces davanti e lunghezza a terra · controllo del disegno vettoriale

File: `capo2.svg` (viewBox 0 0 2880 1620 = pagina 11 resa a 4×, un solo foglio, nessun offset).
Sorgente: PDF Laboratori 4, pagina 11 (`hi-11.png`). Nessun `<image>` nell'SVG: solo `<path>`, `<line>`, `<text>`.

## Figure (tutte intere, con margine)
| # | Figura | Contenuto |
|---|--------|-----------|
| 1 | Fase di trasformazione 1 | tracciato grigio con punti A B C D E F P P1 |
| 2 | Fase di trasformazione 2 | tracciato grigio, 3 linee guida ciano per P P2 P3 |
| 3 | Mappa di trasformazione | tracciato grigio + linee di trasformazione rosse tratteggiate + sigle ciano/grigie |
| 4 | Sagoma del davanti con pinces | sagoma azzurra piena, asse DF, scritte bianche |
| 5 | Mappa di trasformazione del dietro | tracciato grigio con ripresa + rosso tratteggiato |
| 6 | Sagoma del dietro | sagoma azzurra piena con ripresa, asse DF, scritte bianche |
| – | **Cintura** | **Nel PDF non c'è nessuna figura della cintura**: a p. 11 è solo testo («rettangolo di tessuto alto 6 cm…»). Non disegnata. |

Pagine 9–10 hanno solo il testo, il figurino acquerello, il «Plat» e la «Rappresentazione dei volumi» (immagini di altro tipo, non cartamodelli): non ridisegnate, non erano nell'elenco del capo.

## Colori e spessori (campionati dai pixel)
- Tracciati grigi: `#bcbcbc`, spessore 2,0 px (corretto dopo la verifica separata) (il tratto originale è sfocato, ~4 px a metà altezza; ho tenuto lo stesso «inchiostro» totale).
- Linee di trasformazione: `#f4949b` tratteggiate, spessore 1,6; tratto 7 px e vuoto ≈6 px (periodo 12–14 px, misurato e allineato per ogni linea). Corretto dopo la verifica separata.
- Sagome: `#5bc5f2`; asse DF `#6aa7c6` spessore 2,6 (verificato sui pixel).
- Sigle ciano `#4fc0f0`, grigie `#7d7d7d`, bianco nelle sagome.

## Scritte riportate
Font Figtree (peso 500). L'originale è un carattere con grazie: la forma delle lettere non è identica, testo, posizione e centro sì. Le didascalie sono allargate/strette con `textLength` alla larghezza misurata.

| Figura | Testo | Posizione (centro x, linea di base y) | Corpo |
|---|---|---|---|
| 1 | A, P, B, C, D, E, P1, F | (523,805) (596,790) (676,796) (492,964) (700,960) (512,1489) (618,1477) (688,1487) | 23 px |
| 2 | P, P2, P3, P1 | (824,789) (866,778) (928,790) (878,1482) | 23 px |
| 3 | A, P, P2, B, P3, C, D, E1, E, P1, F, F1 | A(1090,792) P(1152,795) P2(1174,772) B(1267,785) P3(1211,812) C(1061,944) D(1286,955) E1(1063,1490) E(1085,1498) P1(1165,1498) F(1239,1498) F1(1264,1491) | 17 px |
| 4 | «Pantalone 1a» / «davanti» | (1495,904) / (1495,937) bianco | 15 px |
| 4 | DF (ruotato, si legge dal basso) | (1429,1249) | 15 px |
| 6 | «Pantalone 1a» / «dietro» | (2306,1011) / (2306,1049) bianco | 15 px |
| 6 | DF | (2283,1327) | 15 px |
| didascalie | «Fase di trasformazione 1 e 2» (720,1550) 30 px; «Mappa di» (1163,1529) e «trasformazione» (1163,1550) 19,5 px; «Sagoma del davanti» (1451,1529) e «con pinces» (1451,1550) 19,5 px; «Mappa di trasformazione del dietro» (1823,1546) 22 px; «Sagoma del dietro» (2288,1546) 22 px | | |

Corpi: nella figura 3 le sigle originali sono molto piccole (altezza della maiuscola ~11 px ≈ corpo 16). Le ho messe a **17 px** (sotto il minimo di 22) perché a 22 si sovrappongono alle linee (P2, P3, C, P). Se si vuole 22 px vanno spostate a mano. Le scritte bianche e DF delle sagome sono a **15 px**, bianco al 75 %, come l'originale (corretto dopo la verifica); «Pantalone 1a» del dietro centrato a x 2306. Le altre sigle sono a 23 px (l'originale ~ 23).

## Scarti misurati (px sul viewBox 4×)
Metodo: scheletro dell'originale (soglia colore) ↔ campioni a 0,5–1 px dei tracciati dell'SVG, nelle due direzioni. Escluse le zone delle sigle.

| Elemento | originale→SVG: massimo / 99° pct | SVG→originale: massimo |
|---|---|---|
| Linee grigie (rette e curve) | 5,18 (9 pixel su 11 221 oltre 1,5) / **0,92** | 2,35 (3 punti oltre 2) |
| Contorno sagome azzurre | **1,09** / 0,81 (nessun punto oltre 1,5) | 1,84 |
| Linee rosse tratteggiate (scheletro delle linee chiuse) | 6,39 / 2,78 | 3,33 |

Lettura onesta dei massimi:
- Grigio: i 9 punti oltre 1,5 sono 4 microzone: punta della ripresa del dietro (mappa), attacco delle guide ciano (1197,782), un tratto di bordo in alto della fase 2 (894,802), 2 pixel isolati. Fuori da questi, rette entro 1,5 e curve entro 2 sono rispettate (99° percentile 0,92; il massimo SVG→originale 2,35 in 3 punti).
- Rosso: lo scarto «massimo» 6,39 e il 99° 2,78 sono in gran parte un artefatto della misura: il tratteggio rosso è largo 2–3 px sfocati e dove due linee rosse distano meno di 12 px (zona F della mappa, y 1240–1330) lo scheletro dell'originale cade a metà tra le due. Le due linee a F sono state ridisegnate a mano come rette (da D e dal punto della curva fino a F) e coincidono con i centri dei trattini misurati (scarto <1 px). Restano da controllare a occhio: trattino orizzontale che finisce a D e la curva rossa in alto a destra della mappa (fase tratteggio sfasata di qualche pixel, riga 783–794).
- Non ho calcolato uno scarto separato rette/curve: i pezzi retti sono accettati solo se la retta ai minimi quadrati sta entro 1,5 px da tutti i pixel dello scheletro; le curve sono spline lisce con scarto quadratico ~0,35 px dallo scheletro.

## Correzioni dopo la verifica separata (capo2_verifica.md)
Fatte: testo nelle sagome 15 px e tenue; trattini rossi 7+6 px, colore meno saturo; trattino sotto E (x≈1083) e quello di P1 (x≈1163) allungati fino alla linea di base (y≈1482); aste P2/P3 spesse 1,2 px e P3 da (1198,780) a (1209,798); grigi più chiari/sottili. Misure rigenerate (tabella sopra, invariate per geometria).
Non riprodotto: l'«angolo rosso arrotondato in (1912,1228)»: lì il tratto rosso è una verticale diritta (x≈1915 da y 1150 a 1315); l'angolo vicino, in (1929,956), è vivo nel render. Se il punto segnalato è un altro, indicare le coordinate.

## Difetti trovati / corretti / residui
Corretti: sagome non chiuse (riempimento spezzato), angoli arrotondati dalla spline (ora tagliati agli angoli), tratti grigi nascosti dal rosso, linee rosse doppie a F, punta della ripresa del dietro, tratto alto della fase 2 mancante, tracciati nati dalle lettere (scartati).
Residui:
- Fase dei trattini rossi non sempre identica all'originale (la posizione della linea sì).
- Angoli: i vertici non sono forzati al punto di incontro esatto: possono esserci 1–2 px di sormonto o spazio.
- Le guide ciano P/P2/P3 (fase 2 e mappa) sono misurate con precisione di ±2 px (la lettera è attaccata alla guida).
- Il gradiente di sfocatura dell'originale non è riprodotto (tratti netti).
- Asse DF disegnato con retta unica (misura dei centri: scarto 0,9 px).

## Dubbi (scritte)
- «Pantalone 1a» (sagoma davanti e dietro): letto «1a» come nel PDF (potrebbe essere «1ª»); riportato «1a».
- Sigle E / F della mappa (grigie) mentre E1 / F1 sono ciano: riportato come nell'originale.
- Posizione esatta di P2 della mappa (grigio) e delle sue guide: ±2 px.

## Cosa NON ho verificato
- Il confronto glifo per glifo delle sigle (carattere con grazie vs Figtree).
- La cintura (non c'è figura).
- Nessun controllo da parte di una sessione diversa: va fatto.

## Rigenerare il confronto
```
cd /tmp/claude-0/s/307415663868/scratchpad/work_capo2 && ./run_all.sh
# produce ../wt/figure/capo2.svg, final.png (render), confronto.png (verde = solo originale, rosa = solo SVG)
# solo misure:  python3 misura.py
# zoom di una zona:  python3 ovl.py final.png X0 Y0 X1 Y1 SCALA out.png
```
