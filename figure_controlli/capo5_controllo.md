# Capo 5 · Pantaloni lunghi jeans · controllo del disegno vettoriale

File: `capo5.svg` (viewBox `0 0 2880 1620`, cioè la pagina 21 resa a 4×; nessuna mappa di offset, una sola pagina). Nessun `<image>`, nessun raster incorporato (verificato: 0 occorrenze).

## Pagine controllate
- **p19**: solo testo, il figurino ad acquerello e i disegni «Plat» / «Rappresentazione dei volumi». **Non sono cartamodello**: non ridisegnati (stile diverso, a tratto nero e rosso, e non in elenco).
- **p20**: solo testo, nessuna figura.
- **p21**: tutte le figure del cartamodello. Il testo del corpo pagina (lato sinistro) non fa parte del disegno e non è riportato.

## Figure ridisegnate (p21)
Gruppo destra (davanti): mappa di trasformazione (davanti); sagoma del davanti; sagome delle bottoniere (2 pezzi); sagoma della paramontura della tasca; sagoma della controtasca; sagoma del sacco tasca piccolo; sagoma del sacco tasca grande; sagoma dei passanti; sagoma del taschino (davanti).
Gruppo sinistra (dietro): mappa di trasformazione (dietro); sagoma del dietro; sagoma del taschino (dietro); seconda trasformazione della baschina (in due pezzi, solo contorno); sagoma della baschina (intera).
Totale: 12 sagome piene, 2 mappe, 2 baschine a contorno, 11 «DF», linee del filo.
Nota: la cintura non ha una figura propria nella pagina (nell'elenco di DETTAGLIO_D compare ma sulla p21 non c'è): non c'è nulla da disegnare.

## Struttura dell'SVG (gruppi con id)
`sagome` (riempimento #5bc5f2, bordo #7fa3b8 1,6 px), `linee_filo` (#639eb7, 2,4 px), `tracciati` (grigio #b4b4b4, 2,2 px), `didascalie` (#7a7a7a), `sigle_punti` (#45c4f5), `testi_nelle_sagome` (bianco). Colori campionati dai pixel; spessori scelti per eguagliare l'integrale di inchiostro dell'originale.

## Scritte riportate (tutte `<text>` in Figtree)
| Figura | Testo | Posizione (x centro, y base, su 2880×1620) | Dim. |
|---|---|---|---|
| Mappa davanti | B, H, D, D1, N, A, I, F, E, E1, G, C, C1 | sul riquadro delle sigle dell'originale (centrate sull'ingombro originale) | 22 px (originale ~17) |
| Mappa dietro | A, B, D, D1, C, C1, F, E | idem | 22 px |
| Mappa davanti | «Mappa di trasformazione» | 2046, 945 | 22 |
| Sagoma davanti | «Sagoma del davanti» | 2370, 945 | 22 |
| Sagoma davanti (interno) | «Pantalone 1d» / «davanti» | 2369, 301 / 2369, 338 | 22 (orig. ~17) |
| Bottoniere | «Sagoma delle bottoniere» | 2710, 256 | 22 |
| Paramontura | «Sagoma della» / «paramontura della tasca» | 2710, 426 / 2712, 450 | 22 |
| Controtasca | «Sagoma della» / «controtasca» | 2711, 594 / 2712, 618 | 22 |
| Sacco tasca piccolo | «Sagoma del sacco tasca» / «piccolo» | 2711, 818 / 2710, 842 | 22 |
| Sacco tasca grande | «Sagoma del sacco tasca» / «grande» | 2712, 1022 / 2711, 1047 | 22 |
| Passanti | «Sagoma» / «dei passanti» | 2522, 1184 / 2524, 1208 | 22 |
| Taschino (davanti) | «Sagoma» / «del taschino» | 2711, 1184 / 2711, 1208 | 22 |
| Mappa dietro | «Mappa di trasformazione» | 1030, 1564 | 22 |
| Sagoma dietro | «Sagoma del dietro» | 1384, 1564 | 22 |
| Sagoma dietro (interno) | «Pantalone 1d» / «dietro» | 1385, 1041 / 1385, 1084 | 22 |
| Taschino (dietro) | «Sagoma del taschino» | 1732, 1013 | 22 |
| Baschina in due pezzi | «Seconda trasformazione» / «della baschina (in due» / «pezzi)» | 1733, 1234 / 1260 / 1287 | 22 |
| Baschina intera | «Sagoma della» / «baschina (intera)» | 1732, 1440 / 1733, 1466 | 22 |
| 11 sagome | «DF» ruotato di −90° (si legge dal basso in alto), bianco | sul punto originale | 17 px (spazio stretto, la striscia dei passanti è larga 22 px) |

Le scritte originali sono in carattere con grazie, molto piccole (altezza maiuscole ~12 px a 4×): rese in Figtree a 22 px come da brief. Le larghezze delle didascalie risultano entro circa ±8% dell'originale (tabella nello script, `work_capo5/captxt.json`); alcune sigle (C/C1, D/D1) si toccano o toccano la linea come nell'originale.

## Scarti massimi misurati (a 4×, px)
| Elemento | Metodo | Scarto massimo | p99 |
|---|---|---|---|
| Sagome (12 contorni) | isolinea 50% del colore dell'originale (sub-pixel) contro bordo disegnato | **1,03** (originale→disegno 0,94) | 0,65 |
| Sagome | stesso, banda d'alone 25–75% | 0,98 | 0,61 |
| Sagome | contro maschera binaria R<173 (misura più grezza) | 3,0 / 3,55 | 2,25 / 2,45 |
| Tracciati grigi (mappe, baschine, contorni) | scheletro dell'originale contro scheletro del disegno | **2,8** (disegno→originale 2,0) | 1,45 (orig→disegno), 2,0 (disegno→orig.) |
| Rette lunghe (≥35 px, 52 segmenti) | riadattamento ai minimi quadrati pesati sull'inchiostro | rms dei residui medio 1,09, max 1,48 (include la larghezza stessa della linea) | – |

Lettura onesta: le sagome sono entro ~1 px dall'isolinea del colore; la maschera binaria dà 3–3,5 px perché alcuni bordi dell'originale hanno un alone sfumato largo fino a 10 px (es. fondo del sacco tasca piccolo, bordo alto del davanti): lì la posizione «vera» del bordo è incerta di ±2–3 px già nell'originale. Sulle linee grigie lo scarto 2,8 è nei punti dove la sigla (G, H) copre il tracciato nell'originale: la linea sotto la lettera non è visibile e la mia linea passa leggermente diversa. Lo scheletro ha di per sé ±1 px di quantizzazione: il confronto scheletro/scheletro non separa bene 1,5 da 2 px. **Il criterio «rette entro 1,5 px, curve entro 2 px» è rispettato per le sagome e nella gran parte dei tracciati; non posso garantire 1,5 px su ogni singola retta con un metodo indipendente dallo scheletro.**

## Difetti trovati e corretti
- Contorni a gradini e tremolanti delle sagome grandi → contorno sub-pixel dal campo di colore, lisciato: corretto.
- Cuneo della cucitura del fianco in D1 (dietro): due linee a <4 px che lo scheletro fondeva → ridisegnate come due rette esplicite sui picchi di inchiostro.
- Briciole dello scheletro (tratti di 1–3 px ai nodi, sporgenze) → eliminate; rette ricalcolate sul baricentro dell'inchiostro.
- Linee troppo spesse (prima 3 px) → 2,2 px con grigio calibrato.

## Difetti residui
- Piccole **tacche** (segni di 4–6 px sui fianchi delle mappe e delle sagome grandi, e due puntini di riferimento sulla linea G della mappa davanti, circa x 1955 e 1980): quelle sui contorni delle sagome piene e sui fianchi della mappa sono rese; i due puntini sulla linea G non sono ridisegnati.
- Il tratto di linea coperto dalle sigle (G, H, E, E1, C, D1) non esiste nell'originale e non è stato aggiunto.
- Le sagome hanno un bordo grigio-azzurro sottile (stesso effetto dell'originale) e non un vero tratto: l'alone sfumato dell'originale non è riprodotto.
- I contorni sono polilinee fitte (tolleranza 0,55 px), non curve di Bézier: ingranditi restano lisci ma non sono «curve vere» in senso stretto.
- Caratteri: Figtree al posto del carattere con grazie dell'originale (come da brief).

## Dubbi (non inventati)
- «Pantalone 1d»: la «1d» minuscola dell'originale è molto piccola; letta «1d» (potrebbe essere «ld»).
- «DF»: tutte e 11 le scritte verticali sono minuscole e ruotate; lette «DF» (coerente con le altre mappe del PDF).
- Sigla «I» nella mappa davanti (x ~2010, y ~67–79): larghezza 4 px, letta come «I» maiuscola (potrebbe essere «l»).
- Nella mappa dietro le sigle «D» e «D1» sono sovrapposte nell'originale: riportate come due scritte distinte, D in alto a destra e D1 sotto a sinistra.
- Non verificato: il colore esatto del testo delle didascalie (campionato solo il picco chiaro, scelto #7a7a7a); la posizione esatta delle basi del testo interno alle sagome (±2 px); il rendering in browser (controllato solo con cairosvg).

## Rigenerare il confronto
```
bash /tmp/claude-0/s/307415663868/scratchpad/work_capo5/run_all.sh
```
Rigenera `capo5.svg` e stampa le misure (`compare.py`, `cmp_sag2.py`; `cmp_sag.py` è la misura sulla maschera binaria). Immagini di confronto: `work_capo5/render.png`, `work_capo5/diff.png`.
