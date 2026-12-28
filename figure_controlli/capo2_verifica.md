# capo2.svg · verifica separata (confronto a 4× con hi-11.png, p. 11)

Esito: NON OK (geometria buona, ma restano difetti medi/bassi)

Passa: viewBox 0 0 2880 1620, nessun <image>, XML valido (xmllint), nessuna figura tagliata. Sagome azzurre: scarto >3 px solo 113 px su 261k. Rette e curve grigie entro 1,5/2 px su tutte e 6 le figure (nessun cluster oltre 3 px). Curva rossa in alto a destra della mappa davanti: scarto <=2 px (x 1252 a y~870). Rosso che finisce a D: arriva a D (1277,950), OK. Elenco scritte: tutte presenti, nessuna in più, ortografia identica; bbox di didascalie ed etichette entro 5 px (textLength).

## Difetti
1. MEDIO · testo nelle sagome (1380-1620,870-960 e 2200-2400,980-1070): corpo troppo grande (larghezza ~120 px contro ~82 dell'originale, altezza maiuscole ~17 contro ~13, quindi circa 1,45×, font 22 -> circa 15). Nell'originale è bianco tenue (alpha ~0,7); nel SVG è bianco pieno. "Pantalone 1a" dietro: centro x 2295 contro 2306 (11 px a sinistra). Righe davanti ok (x 1495).
2. MEDIO · dash rossi: periodo giusto (12,7 / 13,7 px) ma tratto troppo lungo: 9-10 px contro 7 px, con vuoti di ~3 px contro ~6. Fase: verticali sfasate di 2 px; orizzontali (y~898, y~943, y~890 x1190-1280) sfasate di 3-7 px a fine linea (periodo 13,3 contro 13,7). Rosso più saturo (circa #f3828a contro rosa più chiaro).
3. MEDIO · trattino rosso sinistro della mappa davanti (linea sotto E, x~1083): finisce a y=1470; nell'originale arriva a y~1482-1492 (baseline). Mancano 12-22 px. Anche P1 (x1163: 1475 contro 1481) è corto di 6 px.
4. BASSO · asta del richiamo P3 (mappa davanti): nell'originale parte da (1198,780) e arriva a (1209,798), sottile ~1,2 px; nel SVG parte da (1189,~777) (dal nodo di P2), spessore ~2,6 px. Spostare la partenza di ~9 px a destra e assottigliare. Stessa asta di P2 troppo spessa.
5. BASSO · grigi: tratti più scuri/spessi dell'originale (min 176 contro 199 su fig. 1, larghezza ~3 px contro ~2,5); #b0b0b0 2,2 px -> circa #bcbcbc 1,8 px.
6. BASSO · carattere: l'originale ha etichette e didascalie con slab serif; il SVG usa Figtree (scelta di kit, solo da segnalare). Etichette 17 px: bbox in altezza leggermente più alto (+2-3 px) per i discendenti, ok.
7. BASSO · dietro, mappa: in (1912,1228) la riga rossa orizzontale gira con un angolo arrotondato verso il basso; nell'originale il tratto verticale parte dritto. Marginale.

## Non verificato
Colore esatto dei testi in bianco/trasparenza (stimato a occhio, immagine originale sfocata); controllo dei bordi sub-pixel a risoluzione maggiore di 4× (l'originale è un raster 110-250 ppi, sfocato). Non ho letto capo2_controllo.md.

---

## Ricontrollo (secondo controllore separato, SVG corretto vs hi-11.png a 4×)

Esito: **OK con residui bassi** (nessun difetto medio rimasto).

Invariati/OK: XML valido (xmllint), viewBox 0 0 2880 1620, nessun `<image>`. Sagome azzurre: orig→svg >2 px 0,00 %, svg→orig >2 px 0,06 % (54 px >3 su 258k). Rette/curve grigie: svg→orig >2 px 1,7 % (133 px >3, max 7 px, solo estremità/etichette); orig→svg la differenza viene dal bordo-alone delle sagome e dal logo fuori figura (x 2546-2644, y 1476-1504, non fa parte del capo), non da tratti mancanti. Scritte lettera per lettera: invariate rispetto al primo controllo (nessuna in più o in meno; didascalie con textLength).

Stato dei 7 difetti:
1. **Risolto** (testo nelle sagome): font 15, bianco con opacità 0,75. Larghezza «Pantalone 1a davanti» 80 px contro 80 px (x 1455-1535), «davanti» 1472-1519 contro 1471-1519, centri uguali. Residui bassi: baseline più bassa di 3-5 px nell'SVG (davanti 893/926 contro 890/922; dietro 1000/1038 contro 995/1033); «Pantalone 1a» dietro largo 81 px contro 93 (centro uguale 2305,5); bianco leggermente più pieno (R medio 190 contro 175).
2. **Risolto in gran parte** (trattini rossi): lunghezza 6-7 px come l'originale, periodo 12-13 px. Fase: linea y~898 entro 2 px; y~943 deriva di 3-4 px a fine linea; verticali x~1083 sfasata di 4-5 px; x~1164 di 14 px nella parte alta (la fase non conta, la lunghezza sì). Residuo basso: nel dietro (x~1914) l'originale ha trattini larghi ~3 px, l'SVG ~1,8 px (stroke 1,6): rosso un po' più sottile.
3. **Risolto**: trattino sotto E (x~1083) arriva a y 1480-1486 come l'originale (1479-1485); P1 (x~1164) arriva a y 1480 contro 1483.
4. **Risolto**: asta P3 da (1198,779) a (1209,798) come l'originale; asta P2 da (1178,769) a (1186,779); spessore sottile corretto. Manca solo un minuscolo tick grigio verticale a (1198,782-787) presente nell'originale (trascurabile).
5. **Risolto**: grigi #bcbcbc 2,0 px, visivamente allineati all'originale (l'SVG è solo di poco più scuro/netto).
6. Invariato (scelta di kit, non difetto): originale con slab serif, SVG Figtree.
7. **Falso allarme**: a (1912,1228) l'originale ha un tratto verticale dritto, e nell'SVG pure; non c'è nessun angolo (nemmeno arrotondato) in quel punto. All'unico angolo reale (orizzontale y~955 che gira in verticale a x~1931) i due disegni coincidono entro 2 px.

## Non verificato (ricontrollo)
Colore esatto dei bianchi (stima da medie pixel, originale sfocato); fase dei trattini oltre ±5 px; scritte non riesaminate una a una dopo la correzione (solo font/posizione delle 6 scritte nelle sagome e delle etichette P2/P3/E/P1/D/C). Nessun uso di git, SVG non modificato.
