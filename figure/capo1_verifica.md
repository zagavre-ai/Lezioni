# Verifica capo1.svg (controllore separato, misure rifatte a 4×)
Esito: NON OK (difetti lievi/medi, nessuno bloccante sul tracciato; da correggere 3 punti).

Misure (distanza tra maschere originale/SVG, px a 4×): grigio p95 1–2 (p99 ≤3), celeste p95 0–3, rosso p95 ≤1 sull'originale. Rette e curve entro 1,5/2 px su tutte le figure p7 e p8 (davanti, dietro, cintura, 10 parti, fianchi, strisce, pinces p8). Colori: azzurro pieno #5BC5F2-like identico (campione 242,197,91 BGR uguale), grigi un po' più scuri dell'originale (SVG ~173 vs orig ~208 a metà linea: l'originale è sfocato), rossi e celesti ok.
SVG valido (XML ok), viewBox 2880x3240, 0 <image>, nessuna figura tagliata. 92 <text>.

## Difetti
1. MEDIO – punta delle pinces nelle SAGOME troncata e smussata (fondo piatto largo ~6 px, ~23–25 px più corta dell'originale):
   - sagoma davanti: punta a x≈840–850, y≈542 (orig ≈ y 566, a V acuta); la linea centrale parte con un vuoto di ~12 px sotto la punta (orig continua nella punta).
   - sagoma dietro: punta a x≈1900, y≈638 (orig ≈ y 660+, V acuta).
   - residuo "pince sinistra/centro del davanti" NON risolto del tutto per la sagoma.
2. BASSO – corpi delle scritte più grandi dell'originale di ~25–30%: etichette punti (22 px vs ~17), "Pantalone 1 / davanti / dietro" (20 px, ~+25%), numeri 1–10 p8 (25 px vs ~19; "10|10" si toccano), didascalie p7 (20 px). Il testo è corretto, ma i corpi non sono uguali.
3. BASSO – font didascalie: originale con grazie (serif), SVG in Figtree (accettabile, parole identiche).
4. BASSO – dietro p7, tracciato: grumo rosso (3–4 tratteggi sovrapposti) intorno a G/G3, x≈1185–1230, y≈556–600, più fitto dell'originale; asse rosso pince dietro e davanti con grumo in alto (≈x1283,y571; x365,y528) e asse davanti più corto di ~15 px dell'originale (fine a y≈595 vs Q≈610). Tratteggi curvi dietro: posizione ok.
5. BASSO – sagoma dietro p7: piccolo gradino ~3 px nell'angolo alto a sinistra (≈x1664–1675,y≈553) assente nell'originale.
6. BASSO – p8 davanti con cintura: due righe orizzontali ravvicinate (cintura/pantalone, y≈1620+~430) con scarto di 2–3 px rispetto all'originale in un tratto (visto in overlay, linea azzurra); non oltre 3 px.
7. Fianchi ondulati p8, strisce, pinces p8, fondo e riga D4–D3, tracciato davanti/dietro: confermati entro tolleranza (scarto ≤2 px).

## Scritte
Presenti e uguali lettera per lettera: davanti G,G1,G2,M,P,A1,A,P1,P2,Q,F,B,H,L,C,I,D2,N,D1,D,E2,O,E1,E; dietro G4,H,H1,H2,A2,G,G3,A1,L,F,B,B1,C,C1,I1,I,I2,D2,D1,D3,D4,E4,E2,E1,E3; cintura A,B,C,D; "Pantalone 1 davanti/dietro", "DF" (x2, ruotato), 4 didascalie p7, numeri 1…10 10…1 e didascalia p8 (5 righe). Nessuna mancante o in più sulle figure. Apici/pedici: nessuno (G1, A2, ecc. sono scritti in linea come nell'originale). Testo di pagina e logo esclusi di proposito.

## Non verificato
Colore esatto di ogni singola etichetta (grigio/celeste) punto per punto; verifica OCR dell'originale (nessun tesseract: confronto a vista); spessori esatti (originale sfocato).

## Ricontrollo (controllore separato, SVG rasterizzato 2880×3240 con cairosvg e confronto a 4× con hi-07/hi-08; ritagli affiancati in /tmp/claude-0/s/307415663868/scratchpad/rc1/)
Esito: QUASI OK — 1 difetto residuo medio-basso (punta pince dietro 11 px corta), 2 minori. XML valido, 0 <image>, 92 <text> con le stesse parole di prima.

Coordinate: l'SVG usa le stesse coordinate dei PNG a 4× (p7 y=0, p8 y+1620), quindi i numeri del disegnatore (612/649) e i miei sono confrontabili. I «566/660» del primo controllo erano misti: 566 non è la punta (è la parte alta della V).

1. Punte pince (misurate sull'estremo del tratto grigio):
   - DAVANTI: originale ≈ y610 (x≈842), SVG 612 (x 841.5) → RISOLTO (scarto ≈2 px). Profilo della V (larghezza del bianco a y540…600) originale 12/9/9/5/4/1/0 vs SVG 13/11/9/6/4/2/0. Il filo interno (x 837.5) parte dalla punta (612) e prosegue sotto; nell'originale sale lungo il bordo della V: a vista continuo, OK.
   - DIETRO: originale ≈ y660 (x≈1792), SVG 649 (x 1792.5) → punta ancora ~11 px più corta (V un po' più corta, ma stessa larghezza e profilo fino a y630: 4 vs 3 px). RESIDUO (> 2 px), basso: la V resta acuta, non più smussata.
   - Filo verticale dietro (x≈1761): originale parte da y562 (bordo), SVG da y576 → 14 px più corto (nuovo residuo minore, in alto).
2. Corpi scritte: ora uguali. Larghezze imposte con textLength: «Pantalone 1» orig 81 px = SVG 81 px; didascalie p7 e numeri p8 stessa larghezza. Etichette punti 17 px (G, G4, H1… visivamente pari all'originale, appena più scure/nitide). I due «10» di p8 NON si toccano: spazio di 2 px (soglia 215/235) tra 0 e 1; internamente «10» come nell'originale. RISOLTO. Font didascalie sempre Figtree al posto del serif (accettato).
3. Assi rossi pince: nessun grumo. Zona G/G3 (x1185–1230, y556–600): tratteggi singoli, posizione pari all'originale; componenti rosse SVG 5 vs orig 9 (l'originale è sfocato e spezza i tratti; a vista conto ≈7–8 trattini orizzontali in entrambi nel tratto G3→H1). Asse dietro (x≈1283): resta un piccolo «+» (tacca che sporge sopra il tratteggio orizzontale, ~6 px) assente nell'originale; asse davanti fino a y≈610 (orig 611) → ora OK. Difetto lievissimo.
4. Bordo alto sinistro del dietro: rettilineo (residuo del fit lineare 0,5 px su x1715–1775, gradino di 3 px sparito); angolo arrotondato (r≈2 px) invece di spigolo vivo: lievissimo. Bordo sinistro ±1 px, bordo alto ±3 px (spessore del contorno). Contorno grigio #9CA9AF, bordo originale più chiaro/sfocato: accettabile.

Misure generali: riempimento azzurro, distanza bordo originale→SVG p50 1 px, p95 2 px; p99 5,7 px solo per i buchi bianchi dei testi «Pantalone 1», «DF» (artefatto di maschera). Grigi p95 1 px / p99 2 px (max 7, alla punta dietro). Rossi p95 1,4 px. P8 linee azzurre p95 1 px, max 3 px. Rette entro 1,5 px, curve entro 2 px su sagome, tracciati, cintura, 10 parti, pinces p8; unica eccezione la punta dietro (11 px).
Scritte presenti e identiche: confermate (92, stesso elenco del primo controllo, nessuna mancante/in più).

Non verificato: confronto OCR (nessun tesseract), colore di ogni etichetta, spessori esatti (originale sfocato), p8 grigi con maschera automatica (valori inattendibili, controllato solo a vista e sulle linee azzurre).
