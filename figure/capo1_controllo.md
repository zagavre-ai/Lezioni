# Capo 1 · Pantalone base lunghezza a terra · controllo del ridisegno vettoriale

File: `figure/capo1.svg` (nessun `<image>`, solo `polygon`, `polyline`, `line`, `path`, `text`; XML valido, rasterizzato con cairosvg).
Autore del ridisegno: Supporto D. **Il controllo severo da parte di una sessione diversa NON è stato fatto**: quello che segue è l'autocontrollo di chi ha disegnato.

## Mappa pagina → offset (viewBox 0 0 2880 3240, pixel della pagina resa a 4×)
| Pagina PDF | Gruppo SVG | Offset y | Figure |
|---|---|---|---|
| 7 | `pagina7_cartamodelli` | 0 | tracciato davanti, sagoma davanti, tracciato dietro, sagoma dietro, cintura (rettangolo e rettangolo azzurro) |
| 8 | `<g transform="translate(0,1620)">` → `pagina8_vestibilita` | 1620 | quattro sagome grigie (davanti e dietro, con le pinces), due pezzi lunghi con le due strisce, figura celeste «divisione in 10 parti» con le 18 righe grigie, numeri 1…10…1, didascalia |

Dentro ogni gruppo le coordinate sono quelle della pagina (x, y a 4×). Le figure sono intere, con margine; sono escluse le righe di testo della slide sopra le figure e il logo del centro studi.

## Figure ridisegnate
**Pagina 7**: Tracciato del davanti (contorno grigio, pince, linee rosse tratteggiate di trasformazione, linee guida celesti M/P); Sagoma del davanti (azzurro pieno, filo grigio interno, scritte bianche); Tracciato del dietro (contorno, pince, linee rosse, guide celesti H, H1, H2, G3, I1, I2); Sagoma del dietro; Cintura (rettangolo bianco con contorno grigio, rettangolo azzurro pieno).
**Pagina 8**: sagome grigie della vestibilità (davanti e dietro divisi in sopra/sotto il livello inforcatura, due pezzi lunghi, due strisce), figura celeste «Dietro e davanti suddivisi in 10 parti…» con 18 righe verticali grigie e numeri.

## Colori e spessori (campionati dai pixel)
Grigio tracciati p7 `#A9AEB1` 3 px; grigio p8 `#B4B8BB` 2,2 px; rosso tratteggio `#F08C91` 3,5 px (centro dei trattini campionato ≈ 238,138,144); azzurro pieno `#5BC5F2` (91,197,242) con contorno `#9CA9AF` 2,5 px; filo interno sagome `#6497AC` 3 px; celeste linee p8 `#7CCBF0` 2,6 px; sigle grigie `#7C8187`, sigle celesti `#46B8EE`.

## Scritte riportate (`<text>` Figtree)
Sigle 17 px dopo il controllo separato (prima 22; centro del carattere sul centro misurato nell'originale; sovrapposizioni leggere con i tratti come nell'originale).
| Figura | Testo | Posizione (centro, x y) · colore |
|---|---|---|
| Tracciato davanti | G, G1, M, P, A, H, L, D, N, E | G 282 517 · G1 271 532 · M 350 504 · P 377 503 · A 485,5 523 · H 294 720 · L 371 720 · N 378 1023 · D 493 1032 · E 495 1415 — grigie |
| Tracciato davanti | G2, A1, P1, P2, Q, F, B, C, I, D2, D1, E2, O, E1 | G2 300 543 · A1 445 513 · P1 348,6 538 · P2 386 535 · Q 377 616 · F 278 677 · B 487 676 · C 489 724,5 · I 239 728 · D2 257 1032 · D1 454,5 1023 · E2 263,5 1415,5 · O 382,5 1404 · E1 456,5 1404,5 — celesti |
| Tracciato dietro | H, G, G3, A1, B, C, I1, D2, D1, E2, E1 | H 1288 511 · G 1167 579,5 · G3 1217 595 · A1 1326 588,5 · B 1355 715 · C 1355 766 · I1 1088 751 · D2 1178,5 1059,5 · D1 1335,5 1059,5 · E2 1177,5 1421,5 · E1 1335,5 1421,5 — grigie |
| Tracciato dietro | H1, H2, G4, A2, L, B1, C1, F, I, I2, D4, D3, E4, E3 | H1 1259 530 · H2 1319 530 · G4 1198 545 · A2 1382,5 577 · L 1286 674,5 · B1 1395,5 723 · C1 1394,5 776,5 · F 1171 723 · I 1139,5 764 · I2 1074 800 · D4 1138 1067 · D3 1376,5 1067 · E4 1138,5 1431,5 · E3 1376 1433 — celesti |
| Cintura | C, A, D, B | C 2129 950,5 · A 2696 951 · D 2129 997,5 · B 2695,5 997,5 — grigie |
| Sagoma davanti | «Pantalone 1», «davanti», «DF» (ruotato −90°) | 892 701 (largh. 88) · 892,5 738 (61) · 828,5 1224 — bianche |
| Sagoma dietro | «Pantalone 1», «dietro», «DF» (ruotato −90°) | 1797 789 (90) · 1805 833 (56) · 1750 1191 — bianche |
| Didascalie p7 (20 px, larghezza forzata con `textLength`) | «Tracciato del davanti / dei pantaloni base», «Sagoma del davanti / dei pantaloni base», «Tracciato del dietro / dei pantaloni base», «Sagoma del dietro / dei pantaloni base» | centri x 380, 846, 1255, 1761; basi y 1505-1537 — grigie |
| Vestibilità p8 | numeri «1 2 3 4 5 6 7 8 9 10 10 9 8 7 6 5 4 3 2 1» (25 px) | base y 675 (+1620), un numero per ogni intervallo tra le righe — grigi |
| Vestibilità p8 | «Dietro e davanti suddivisi in 10 parti / uguali sul livello inforcatura. Ognuna / riceverà la stessa quantità di vestibilità / in base alla quantità di gradi da / aggiungere o togliere.» (24 px, `textLength`) | centro x ≈ 2608,5, basi y 1274, 1303, 1332, 1361, 1390 (+1620) — grigie |

## Misure (a 4×, 2880×1620 per pagina)
Metodo A (scarto del tratto): per ogni primitiva grigia/celeste, ogni 3 px si misura lo scarto tra il tratto SVG e il centro della cresta di scuro dell'originale (profilo perpendicolare, baricentro). Script: `work_capo1/measure.py`.
- Pagina 7, 23 tratti grigi, 2396 punti: **95° percentile 0,44 px; mediana dei massimi per tratto ≈ 1,0 px**; rette lunghe (cintura, centro dietro, gamba sinistra davanti/dietro, fondo davanti): massimo 0,03–0,6 px.
- Pagina 8, grigi: 3335 punti, 95° percentile 0,43 px. Celesti: 1090 punti, 95° percentile 0,52 px.
- **Massimi sopra 1,5 px (non risolti come "entro tolleranza")**: davanti centro 3,8 px e pince sinistra 4,5 px (a y≈590–610, dove la pince e il filo si toccano a meno di 4 px: il profilo cade sull'altra riga, misura ambigua); dietro pince destra 4,5; fondo dietro e riga D4–D3 3,9 (sigle D2/D1/E2/E1 sovrapposte alla riga falsano la misura; la posizione y di 1433,1 e 1067,0 coincide con la cresta misurata a colonna, 1433,1 e 1067,3); fianco destro dietro 2,5 (angolo A2); p8 strisce e pince a 4,2–4,7 (righe a meno di 5 px una dall'altra). **Non ho verificato a mano uno per uno questi punti oltre alla sovrapposizione visiva**: restano come residuo.
- Sagome azzurre (contorni): distanza tra il contorno del poligono e quello dell'originale, 95°–99° percentile 0,96 px (quantizzazione), massimo 2,9 px su 14 pixel (punta della pince / angoli).
Metodo B (copertura): `diffcheck.py` conta i gruppi di pixel dell'originale lontani più di 3,5 px dal tratto SVG dello stesso colore (e viceversa). Risultato finale pagina 7: grigio 5 gruppi ≥25 px (inserti: sigla G3, un tratto del filo interno, due tratti del contorno azzurro che l'originale disegna più chiari); celeste 1; **rosso 0**. Pagina 8: linee grigie/celesti senza gruppi ≥ 25 px salvo le didascalie (caratteri con forme diverse, font diverso) e 3 piccoli tratti: giunzione celeste/grigio a x≈2566 e x≈2809, curva del cavallo a (2584,655).
Immagini di differenza (rosso = solo originale, blu = solo SVG): `work_capo1/capo1_diff_p7.png`, `capo1_diff_p8.png`.

## Linee rosse
Le rette dei tratteggi (13 linee, p7) sono **un solo `path` con `stroke-dasharray`** (lunghezze di ogni trattino e intervallo misurate sull'originale, 4–7,5 px di trattino, passo ≈ 13,7 px). I tratteggi curvi o inclinati (lato sinistro/destro e curve del dietro) sono 74 trattini singoli `line` (nessun dasharray possibile). Il controllo di copertura del rosso dà 0 gruppi ≥ 25 px mancanti; **la fase di ogni singolo trattino non è stata verificata** trattino per trattino.

## Difetti trovati e corretti
- Tracciato automatico iniziale: righe ondulate, pince sinistra perduta, giunzioni sbagliate: sostituito con percorsi guidati, rifiniti sulla cresta del tratto (sub-pixel) e raddrizzati dove sono rette (scarto ≤ 1,5 px).
- Pince p8: punte arrotondate e accorciate di 7–23 px: ricostruite come due rette che si incontrano nella punta misurata (4 pinces).
- Fondo del dietro (p7) troncato a sinistra: ricostruito orizzontale.
- Strisce p8, curve del cavallo p8, righe verticali p8 (18, tutte rette, scarto massimo 1,5 px): aggiunte o rifatte.
- Angoli arrotondati dallo scheletro: riportati allo spigolo con intersezione delle tangenti (maxd 9 px).

## Residui e dubbi (non inventati)
1. **Apici**: nel dietro le sigle grigie B, C, A1 sembrano avere un piccolo apice («B'», «C'», «A1'») nell'originale a 4×; non è leggibile: scritte **senza apice**. Dubbio.
2. «**DF**» ruotato nelle due sagome (bianco, ~20 px): lettura incerta; ho riportato «DF». Corpo 16 px (l'originale è minuscolo).
3. Nelle sigle con numero (G1, P1, H2, A2, B1…) non si distingue se il numero è a pedice: scritte a corpo pieno.
4. **Corpi (dopo il controllo separato):** sigle 17 px, «Pantalone 1/davanti/dietro» 16 px, «DF» 14 px, didascalie p7 18 px, numeri p8 19 px (i due «10» larghi 17 px, non si toccano), didascalia p8 21 px: tutti vicini all'originale, quindi sotto i 22 px richiesti. Carattere originale con grazie sostituito da Figtree; didascalie con larghezza forzata.
5. Alcune sigle celesti/grigie: colore dedotto dal mediano dei pixel (la maggior parte è chiara); G3 e A1 del dietro risultano grigi.
6. Piccole tacche quadre sui fianchi delle sagome p8 (≈ 8 px): approssimate, i fianchi risultano leggermente ondulati lì.
7. Asse rosso tratteggiato della pince del davanti (p7): nel confronto visivo mi sembra meno completo che nell'originale; non verificato trattino per trattino.
8. Il linguaggio del PDF mostra anche figurino e logo: esclusi (non cartamodello).
9. Controllo da parte di un agente separato: **non eseguito**. Non verificato: confronto sovrapposto a mano di tutte le sigle (solo posizioni dai riquadri misurati), pagine 5–6, qualsiasi altra pagina.

## Rigenerare il confronto
```
cd /tmp/claude-0/s/307415663868/scratchpad/work_capo1
python3 build8.py            # estrae pagina 8 (pickle p8.pkl)
python3 run_lines.py 07 480 1440   # estrae sagome e trattini pagina 7 (lines07.pkl)
python3 compare_capo1.py     # riscrive figure/capo1.svg, lo rasterizza (capo1_render.png), confronta, misura
```
Output dell'ultima esecuzione: `work_capo1/last_compare.txt`. Script principali: `final.py` (assemblaggio SVG), `spec7.py` (percorsi del tracciato p7), `refine.py`, `darts.py`, `snap.py`, `diffcheck.py`, `measure.py`.

## Revisione dopo il controllo separato (capo1_verifica.md)
1. Pince delle sagome: punta ora a V acuta. Davanti apice (841,5; 612), dietro apice (1792,5; 649) misurati sull'originale (le quote y 542/638 del controllo erano nel poligono vecchio; apice reale 23–25 px più in basso). Il filo interno del davanti arriva fino alla punta (nessun vuoto).
2. Corpi delle scritte ridotti (vedi punto 4 sopra).
3. Assi rossi pince: tolti i grumi in alto (x≈1283,y571; x≈365,y528); asse davanti allungato di un trattino; tratteggi attorno a G/G3 rifatti: grumi tolti, riga y≈577 e seconda riga y≈583 come rette con passo misurato (dasharray). Il piccolo tratto rosso verticale da G4 non è stato ricostruito (non leggibile).
4. Gradino 3 px nel bordo alto della sagoma del dietro: tolti i vertici a zigzag (bordo ora rettilineo). Riga orizzontale vicino alla cintura nel davanti p8: ricontrollata, scarto misurato ≈1 px (cresta originale y 636/643, SVG 635/643); non corretta oltre. Grigi resi più chiari (#BBBFC1 p7, #C3C6C8 p8).
Rimisura: grigio p7 95° perc. 0,44 px; p8 0,43 px; celeste 0,52 px; rosso: restano 5 piccoli gruppi di trattini ≥25 px non coincidenti nella zona G (il passo dell'originale è irregolare); invariati i massimi ambigui descritti sopra.

## Secondo ritocco (dal ricontrollo)
- Punta pince dietro portata a y=660 (x 1792,5), stessa V. Filo verticale della sagoma dietro (x≈1761) ora parte da y=562. Tolta la tacca a «+» sopra l'asse rosso dietro (x≈1283): l'asse parte ora dal tratteggio orizzontale (y≈580). Angolo alto sinistro della sagoma dietro: spigolo vivo (vertice a 1709,4; 555,2).
- Rimisura solo di questi punti: confronto di copertura invariato (nessun nuovo gruppo ≥25 px); verifica a vista sui ritagli affiancati.
