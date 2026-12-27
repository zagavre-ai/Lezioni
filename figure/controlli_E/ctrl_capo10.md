# Controllo capo10 (Pantaloni alla capri, pag. 37)
Nota metodo: t/confronta.py scrive su t/_r.html condiviso; con più controllori in parallelo ha reso figure di altri capi (cmp/capo10_*.png NON affidabili). Ho usato un renderer privato (ctrl/render10.js, ctrl/cmp10.py → ctrl/capo10_overlay.png, ctrl/capo10_dietro_overlay.png) e distanze pixel orig→SVG (ctrl/diff2.py).
viewBox: davanti 964.61×1080, dietro 1209×1080 circa: tutta la figura dentro, nulla tagliato (OK entrambe).

## DAVANTI (capo10.svg)
Difetti geometria
1. Filo DF nel pezzo azzurro: l'originale parte dal bordo alto (y≈25 viewBox, x≈731... stessa x del filo) e scende fino a y≈1118/2.22; l'SVG parte solo da y≈78 vb (display 172): mancano ~75 px viewBox di linea in alto. DIFETTO GRAVE (scarto 9+ px, tratto mancante).
2. Pince (gamba sx) sul bordo del primo pezzo, x≈160-170 vb, y≈48-110: scarto fino a 2,7 px; la gamba sinistra della pince è spezzata con scalino/“kink” a y≈45 vb e poi corre appoggiata al filo centrale fino a y≈85 vb prima del moncone finale; nell'originale è una retta pulita dalla cima fino alla punta (y≈105 vb). Sopra tolleranza (>2 px) e forma sbagliata.
3. Lati in generale: linee spezzettate a poligonale con piccoli scalini (lato sx alto vicino alla cima, bordo alto sx con scalino a x≈90-95 vb; lato dx tra y≈245 e 330 vb; angolo C del giro vita dx con diagonalino ~9 px vb di troppo a (≈268,217)vb). Scarti misurati 2-3,3 px vb in: angolo C/giro vita dx (x≈300-310, y≈220-225 vb), tratto dx sopra C (y≈590-640 vb in display), angolo A del giro vita sx. Sopra 1,5 px.
4. Angoli di fondo della mappa tratteggiata (in basso a sx e dx, y≈1000 vb): l'SVG ha un trattino diagonale (“tick” a 45°) invece dell'angolo retto del tratteggio originale: scarto fino a 5 px vb (ctrl: x4 417-454,y 2329-2347). Il trattino diagonale è in più.
5. Tratteggio rosa: numero e passo dei trattini OK (vertic. e orizz. 1:1 con l'originale, passo ≈ 47 px a 4x). Primo trattino in alto a sx più corto (18 vs 28 px 4x ≈ 4 vb). Spessore: trattini SVG ~6-7 px 4x contro ~10-11 originale; colore SVG #ef8890 (239,136,144) troppo chiaro: originale più saturo ≈ (235,78,88). Colore/spessore NON simili.
6. Tacche/filo: filo centrale OK; linee A1-C1 e D-E (grigie piene) coincidono; bordo azzurro e fill #5cc4f1 coincidono con l'originale (RGB 91,197,242 vs 92,196,241).
7. Font: l'originale usa un carattere slab-serif (tipo Rockwell/“Bree”) per tutte le scritte; l'SVG usa Figtree sans. Non identiche nella forma (scarti ≈ 3-7 px vb nei contorni delle lettere, in didascalia fino a 7 px).

Scritte (originale | SVG | ok?)
| A (grigio) | A #737373 | ok |
| A1 (azzurro) | A1 #02b7ee | ok (font diverso) |
| B (grigio) | B #737373 | ok |
| B1 (azzurro) | B1 #02b7ee | ok |
| C (grigio) | C #737373 | ok |
| C1 (azzurro) | C1 #02b7ee | ok |
| D (azzurro) | D #02b7ee | ok |
| E (azzurro) | E #02b7ee | ok |
| DF (bianco, ruotato -90°) | DF bianco rotate(-90) | ok |
| Pantalone 1i | Pantalone 1i | ok |
| davanti (riga sotto, bianco) | davanti | ok |
| Sagoma del davanti | 3 <text>: Sagoma / del / davanti | ok (spezzata in 3 elementi, font diverso) |
| Mappa / di trasformazione (2 righe) | Mappa / di / trasformazione (3 <text>) | ok (frammentata) |
Tutte <text>. Nessuna scritta mancante o in più. Colori sigle corretti (grigie A,B,C; azzurre A1,B1,C1,D,E).

Residui davanti: DF mancante in alto (grave); pince sx; tick diagonali agli angoli del tratteggio; colore/spessore del rosa; font.

## DIETRO (capo10_dietro.svg)
Difetti geometria
1. Contorni a poligonale con sfaccettature visibili: curva dell'inforcatura/forchetta (sx, y≈330-460 vb display 230-450 → circa 195-265 vb) sfaccettata, scarti 2-3 px; fianco dx tra giro vita e C con zig-zag (x≈660-665 display, y≈480-560: scalini ~3 px vb, fino a 4,6 px in x 827-870 y 1470-1502 del 4x); lato sx a y≈690-700 display scalino/“kink”.
2. Giro vita sx (display x 85-140, y≈468): tratto orizzontale con scalini a gradino (3-4 piccoli trattini sfalsati) invece di una retta continua: ≈2-3 px vb.
3. Pince: punta nell'originale = V pulito che termina a y≈233 (display); l'SVG chiude la V a y≈205 e poi aggiunge un moncone sottile fino a 233 (forma diversa, scarto 3-4 px sulla punta).
4. Angoli in basso della mappa tratteggiata: tre trattini diagonali spuri (angolo sx x≈188-200, centro x≈386-405 con diagonale lunga ~25 px, angolo dx x≈603-615) invece di angoli retti; scarti 4-4,5 px vb (4x: 530-574, y 2509-2555). In più i trattini centrali B (verticale) terminano con interruzione prima del fondo.
5. Tratteggio rosa: numero e passo OK (stessa sequenza di componenti, passo ≈ 59 px 4x). Trattini SVG più sottili (6-7 vs 11-12 px 4x) e colore #ef8890 troppo chiaro (orig ≈ (222,84,93)). La linea A1-C1 è tratteggiata nell'originale e lo è nell'SVG: ok. Il tratteggio laterale parte nell'orig a y≈640 4x (display 143,680): ok.
6. DF nel pezzo azzurro: parte a y≈35 vb display contro 25 dell'originale: 10 px display (~5 px vb) mancanti in alto. Fine DF a 1062: ok.
7. Fill #5cc4f1 e bordo OK. Font: serif originale, sans nell'SVG; "Sagoma del dietro" e "Mappa di trasformazione" differenti nella forma delle lettere (scarti fino a 7 px).

Scritte (originale | SVG | ok?)
| A (grigio) | A #737373 | ok |
| A1 (azzurro) | A1 #02b7ee | ok |
| B (grigio) | B #737373 | ok |
| B1 (azzurro) | B1 #02b7ee | ok |
| C (grigio) | C #737373 | ok |
| C1 (azzurro) | C1 #02b7ee | ok |
| D (azzurro) | D #02b7ee | ok |
| E (azzurro) | E #02b7ee | ok |
| DF (bianco, -90°) | DF | ok |
| Pantalone 1i | Pantalone 1i | ok |
| dietro | dietro | ok |
| Sagoma del dietro | Sagoma / del / dietro (3 <text>) | ok |
| Mappa / di trasformazione | Mappa / di / trasformazione (3 <text>) | ok |
Tutte <text>; nessuna illeggibile.

Residui dietro: sfaccettature dei contorni (≤3-4,6 px), punta pince, trattini diagonali agli angoli del tratteggio, colore/spessore rosa, font.
