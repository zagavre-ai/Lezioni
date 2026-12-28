# Capo 3 · Pantaloni zampa elefante · controllo del ridisegno vettoriale

File: `capo3.svg` (viewBox 0 0 2880 1620 = pagina 14 resa a 4×). Una sola pagina: nessun impilamento, **offset pagina 14 → (0, 0)**.
Dentro l'SVG tutto è in un gruppo con `translate(0.5 0.5)` (il centro del pixel dell'originale).
Nessun `<image>`; solo `<path>` e `<text>` (Figtree). XML valido; resa con cairosvg a 2880×1620.

## Figure ridisegnate (6, tutte da p. 14)
| id nel file | Figura | Contenuto |
|---|---|---|
| `davanti_prima_fase` | Davanti, prima fase di trasformazione | contorno con pince, diritto filo, 2 linee rosse tratteggiate (vita, ginocchio), punti A B C D E F |
| `davanti_mappa_trasformazione` | Davanti, mappa | contorno nuovo (A1, C1, D1, F1), pince, diritto filo, tratteggi rossi: vita, ginocchio, lato sinistro, lato destro, base D–F; punti A A1 B C C1 D1 D E F F1 |
| `davanti_sagoma` | Sagoma del davanti «anni Settanta» | sagoma celeste con bordo grigio sottile, pince aperta, diritto filo, scritte bianche |
| `dietro_prima_fase` | Dietro, prima fase | come il davanti, con la pince spostata a destra |
| `dietro_mappa_trasformazione` | Dietro, mappa | come la mappa del davanti |
| `dietro_sagoma` | Sagoma del dietro «anni Settanta» | come la sagoma del davanti |

Non presenti sulle p. 12–14 e quindi **non disegnati**: cintura, passanti, tasche. Il testo parla della cintura (rettangolo, taglio 6 cm, finita 3 cm) ma nel PDF non c'è nessun disegno della cintura. Nella p. 12 ci sono solo il figurino acquerellato, i due plat (disegni a mano libera, davanti e dietro) e la «Rappresentazione dei volumi» (foto/disegno): non sono cartamodelli e non li ho toccati. La p. 13 è solo testo.

## Come sono stati ricavati i tracciati
1. Maschere di colore dalla pagina 4× (grigio, rosso, celeste, azzurro pieno), scheletro dei tratti.
2. Ogni linea è un modello vettoriale (rette con 2 vertici, curve di Bézier cubiche) con i vertici condivisi tra i pezzi contigui. I vertici e i punti di controllo sono stati ottimizzati ai minimi quadrati contro la distanza dallo scheletro dell'originale (non è una vettorializzazione automatica a macchie).
3. Sagome celesti: contorno del riempimento a soglia metà (r<175) e stesso fit di rette e curve.
4. Tratteggi rossi: retta (o spezzata a 2 pezzi: lato sinistro e destro della mappa) adattata ai pixel rossi; passo e fase dei trattini ricavati dai centri dei trattini originali (passo 12–13 px, trattino 7,5 px).
5. Scritte: `<text>` Figtree, posizione presa dal riquadro dei pixel di ogni lettera.

Stili (campionati dai pixel; energia dell'inchiostro uguale, perché l'originale è sfocato):
- grigio dei tracciati `#a6a6a6`, spessore 1,6 px; diritto filo uguale
- rosso tratteggiato `#ec878e`, spessore 1,8, trattino 7,5 px, passo 12–13 px (per linea)
- azzurro pieno `#5bc5f2` (= 91,197,242 dell'originale), bordo grigio `#6e6e6e` 1,0 px al 55%, diritto filo nella sagoma `#6e6e6e` 1,1 px al 33%
- sigle celesti `#1eb4ec`, sigle grigie `#808080`, didascalie `#777777`, testi nelle sagome bianco

## Scritte riportate (tutte `<text>`, Figtree)
| Figura | Testo | Posizione (px sul viewBox) | Colore | Corpo/orientamento |
|---|---|---|---|---|
| Davanti · Prima fase di trasformazione | A | (584, 1163) | grigio | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | B | (682, 1153) | grigio | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | C | (760, 1159) | grigio | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | D | (587, 1476) | grigio | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | E | (672, 1465) | celeste | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | F | (760, 1472) | grigio | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | Prima fase | centro x 665, linea di base y 1529 | grigio | 22 px, orizzontale |
| Davanti · Prima fase di trasformazione | di trasformazione | centro x 665, linea di base y 1551 | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | A | (896, 1165) | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | A1 | (922, 1157) | celeste | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | B | (994, 1154) | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | C | (1072, 1162) | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | C1 | (1042, 1172) | celeste | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | D1 | (866, 1473) | celeste | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | D | (906, 1485) | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | E | (1000, 1466) | celeste | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | F | (1064, 1481) | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | F1 | (1102, 1469) | celeste | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | Mappa | centro x 980, linea di base y 1528 | grigio | 22 px, orizzontale |
| Davanti · Mappa di trasformazione | di trasformazione | centro x 980, linea di base y 1551 | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | A | (1508, 1144) | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | B | (1608, 1136) | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | C | (1695, 1144) | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | D | (1512, 1466) | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | E | (1596, 1457) | celeste | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | F | (1695, 1464) | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | Prima fase di | centro x 1574, linea di base y 1519 | grigio | 22 px, orizzontale |
| Dietro · Prima fase di trasformazione | trasformazione | centro x 1574, linea di base y 1540 | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | A | (1811, 1147) | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | A1 | (1837, 1136) | celeste | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | B | (1910, 1136) | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | C | (1998, 1144) | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | C1 | (1973, 1153) | celeste | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | D1 | (1793, 1462) | celeste | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | D | (1825, 1475) | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | E | (1915, 1457) | celeste | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | F | (1991, 1474) | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | F1 | (2022, 1456) | celeste | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | Mappa | centro x 1890, linea di base y 1518 | grigio | 22 px, orizzontale |
| Dietro · Mappa di trasformazione | di trasformazione | centro x 1890, linea di base y 1540 | grigio | 22 px, orizzontale |
| Davanti · Sagoma del davanti «anni Settanta» | Pantalone 1b | (1298, 918) | bianco | 22 px, orizzontale |
| Davanti · Sagoma del davanti «anni Settanta» | davanti | (1298, 951) | bianco | 22 px, orizzontale |
| Davanti · Sagoma del davanti «anni Settanta» | DF | (1287, 1268) | bianco | 22 px, ruotato di 90° (si legge dal basso in alto) |
| Davanti · Sagoma del davanti «anni Settanta» | Sagoma del davanti | centro x 1298, linea di base y 1528 | grigio | 22 px, orizzontale |
| Davanti · Sagoma del davanti «anni Settanta» | “anni Settanta” | centro x 1298, linea di base y 1551 | grigio | 22 px, orizzontale |
| Dietro · Sagoma del dietro «anni Settanta» | Pantalone 1b | (2210, 934) | bianco | 22 px, orizzontale |
| Dietro · Sagoma del dietro «anni Settanta» | dietro | (2210, 968) | bianco | 22 px, orizzontale |
| Dietro · Sagoma del dietro «anni Settanta» | DF | (2198, 1257) | bianco | 22 px, ruotato di 90° (si legge dal basso in alto) |
| Dietro · Sagoma del dietro «anni Settanta» | Sagoma del dietro | centro x 2210, linea di base y 1517 | grigio | 22 px, orizzontale |
| Dietro · Sagoma del dietro «anni Settanta» | “anni Settanta” | centro x 2210, linea di base y 1540 | grigio | 22 px, orizzontale |

Le coordinate sono il centro del riquadro della lettera nell'originale (le didascalie: centro e linea di base).

## Scarti misurati (a 4×, 288 dpi)
Tutti misurati sul codice finale con `confronto.sh`.

| Controllo | Esito |
|---|---|
| **Rette** (64 tratti): distanza del tracciato SVG dalla cresta dell'originale, punti campionati ogni 1 px | **massimo 1,50 px** (gamba destra della pince del dietro, prima fase: 1,50; tratto retto del fianco alto sinistro del davanti, prima fase: 1,44, con 95° percentile 1,32, forse è una curva lievissima; gambe delle pince 1,3–1,44), mediana del 95° percentile 0,61 px |
| **Curve** (18 Bézier: anca/cavallo, fianco, ginocchio) | **massimo 1,36 px** (curva alta destra del dietro, prima fase) |
| Diritto filo (6): centroide della cresta riga per riga | massimo 0,45 px (sagome), 0,29 px (figure bianche) |
| Bordo esterno delle sagome (maschera SVG vs originale) | 99° percentile 1,0 px; massimo 3,0 px **solo sulla punta della pince** (vedi difetti residui) |
| Controllo indipendente sul raster: scheletro dell'SVG reso vs scheletro dell'originale (nei due versi, esclusi lettere e incroci con i tratteggi) | 99° percentile 1,0 px, massimo 2,24 px (il valore minimo possibile dei due scheletri su griglia intera è ±1 px, quindi non è un'altra misura più severa) |
| Tratteggi rossi (13 rette) | scarto del tratto lungo la linea: 0,2–1,8 px, scarto laterale mediano 0,04–0,73 px, massimo 1,6 px (lato sinistro della mappa del davanti, dove il rosso è nascosto dal grigio) |

Dettaglio per pezzo: `work_capo3/measure.json`.
Nota: le rette lunghe (fianchi, orli, diritto filo) stanno sotto 1,4 px; il massimo di 1,50 è nel piccolo tratto della pince, dove le due gambe distano pochi pixel e lo scheletro dell'originale si fonde.

## Difetti trovati / corretti / residui
Trovati e corretti durante il lavoro:
1. Davanti: il diritto filo e la gamba sinistra della pince erano stati fusi (la pince era stata letta più stretta di 5 px). Separati: la gamba sinistra parte a x≈663, il diritto filo a x≈668,5 e scende dal bordo alto.
2. Dietro: le curve del fianco alto destro erano rette (errore 4–5 px). Ora curve di Bézier.
3. Mezzo pixel di sfasamento (indici di pixel contro coordinate SVG): aggiunto `translate(0.5 0.5)` (scarto laterale dei tratteggi sceso da 0,5 a ≈0,05–0,2).
4. Sagoma del davanti: il diritto filo continua nel vuoto della pince fino al bordo alto (come nell'originale); prima partiva dal vertice.
5. Passo dei tratteggi: non è uguale su tutte le linee (12–13 px); ora ricavato linea per linea.
6. Spessore e colore: lo spessore del primo tentativo (1,1 px scuro) non somigliava all'originale sfocato; ora spessore 1,6 chiaro con lo stesso inchiostro totale.

Residui (non corretti):
- **Punta della pince nelle due sagome**: nell'originale la fessura bianca si assottiglia sotto 1 px e la maschera si ferma 3–5 px prima della punta vera. L'SVG ha la punta dove portano le due gambe (3 px più in basso).
- **Dietro, mappa, lato destro, parte alta** (tratteggio rosso quasi sopra il grigio, a ~3 px): nell'SVG 17 trattini su 19 originali rilevati dal controllo automatico; dal confronto visivo le posizioni coincidono, ma non ho una misura numerica pulita lì.
- **Vertice sulla vita del dietro** (G0, dove parte il diritto filo): la vita è spezzata in due rette quasi allineate; non l'ho unita in una sola.
- **Angolo alto destro delle sagome** (davanti): nell'originale c'è uno spigolo a circa (1372, 782) tra una retta e la curva; l'SVG ha una sola Bézier (scarto massimo 0,89 px), quindi lo spigolo è un po' arrotondato.
- Il tratto D–E–F del bordo basso: dove passano il tratteggio rosso e le lettere E/D/F l'originale ha dei vuoti; lì ho continuato la retta (nessuna misura possibile in quel punto).

## Dubbi aperti
- **Carattere e corpo delle scritte.** L'originale usa un carattere con grazie (tipo «Droid Serif»), alto circa 15 px (cap-height 10–11 px). Come da regola ho usato Figtree a 22 px: le scritte sono più grandi e senza grazie, ma centrate nello stesso punto. Ad esempio «Pantalone 1b» è lungo 85 px nell'originale e circa 130 px nell'SVG.
- **Testo identico.** Riportato lettera per lettera: «Prima fase / di trasformazione», «Prima fase di / trasformazione» (nel dietro l'a capo è diverso), «Mappa / di trasformazione», «Sagoma del davanti / “anni Settanta”», «Sagoma del dietro / “anni Settanta”», «Pantalone 1b / davanti», «Pantalone 1b / dietro», «DF» (ruotato). Le virgolette sono tipografiche «“ ”» (nell'originale sono simili, ma a quella risoluzione non distinguo se curve o dritte inclinate).
- **«Pantalone 1b»** nelle due sagome: è il testo della prof (il capo è «zampa di elefante»); riportato identico, da far ricontrollare alla master come possibile anomalia nel materiale della prof. Non corretto.
- **Sigle D ed F nella mappa del dietro e del davanti**: nell'originale hanno frange colorate di sfocatura e passano sotto i tratteggi rossi. Le ho lette come «D» ed «F» (le altre figure hanno le stesse sigle nello stesso punto); posizione ±1 px.
- **«DF» nella sagoma del dietro**: scritta piccola (riquadro 11×17 px), posizione meno precisa di quella del davanti.
- **Colori**: l'originale è sfocato (immagine a 217 ppi ingrandita), perciò il colore «vero» delle linee è ricavato dall'inchiostro totale, non dal valore minimo del pixel. Se si vuole un grigio più scuro e più sottile, basta cambiare due numeri in `build.py` (GREY, SW).

## Cosa NON ho verificato
- Non ho fatto una sovrapposizione grafica «a 4× su tutta la figura» con un secondo agente indipendente: i controlli sopra li ho fatti io, con lo stesso codice con cui ho disegnato (anche se sullo scheletro dell'originale e sul raster reso, non sul modello). Il controllo del §8 («una sessione diversa da chi ha disegnato») resta da fare.
- Non ho misurato il centro delle lettere con precisione sotto ±1 px (sono centrate sul riquadro dei pixel, con corpo diverso).
- Non ho controllato le scritte con un altro metodo di lettura (OCR assente): le ho lette guardando gli ingrandimenti.
- Le Bézier dei fianchi sono approssimazioni del disegno: l'originale ha spigoli e curve sfumati, e ho deciso io dove finisce la retta e comincia la curva.
- Cintura e passanti: non esistono nel PDF.

## Come rigenerare il confronto
```
/tmp/claude-0/s/307415663868/scratchpad/work_capo3/confronto.sh
```
Riscrive `wt/figure/capo3.svg`, rende `r.png` (2880×1620) e `cmp_a.png … cmp_d.png` (originale | SVG affiancati) e stampa tutte le misure. Script: `build.py` (traccia e scrive l'SVG), `models.py`/`sag.py` (modelli di rette e curve), `redfit.py`/`redfit2.py` (tratteggi), `measure.py`, `metrics.py`, `metrics_sag.py`, `grain_check.py`, `red_check.py` (controlli).
