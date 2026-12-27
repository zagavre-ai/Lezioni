# Capo 4 · Pantaloni palazzo — controllo del disegno vettoriale

File: `capo4.svg` (nessun `<image>`; solo `<path>`, `<line>`, `<text>`; font Figtree).
Pagine impilate in verticale, viewBox `0 0 2880 3240` (pixel della pagina PDF resa a 4×, 288 dpi):

| Pagina PDF | Gruppo SVG | Offset y | Contenuto |
|---|---|---|---|
| 17 | `pagina17` | 0 | Prima, seconda, terza fase; mappa di trasformazione per la paramontura; sagoma della paramontura; sagoma del davanti |
| 18 | `pagina18` | 1620 (`translate(0 1620)`) | Stesse 4 fasi per il dietro; sagoma del dietro; sagoma della paramontura; sagoma dei passanti |

Dalla p18 sono state riprodotte solo le figure (y ≥ 870 sulla pagina). Il paragrafo di testo sopra le figure e il logo del Centro Studi non fanno parte del disegno. Le pagine 15–16 non sono state ridisegnate (come da incarico: p17–p18).
I gruppi hanno id: `p17_sagome_azzurre`, `p17_linee_interne_sagome`, `p17_tracciati`, `p17_trasformazione_rosse`, `p17_forbici`, `p17_scritte` (e gli stessi con `p18_`).

## Figure
1. p17 Prima fase di trasformazione (con riprese A-B-C e forbici)
2. p17 Seconda fase (rette tratteggiate rosse G–C e G1–C)
3. p17 Terza fase
4. p17 Mappa di trasformazione per ottenere la paramontura (D, D1, E, E1)
5. p17 Sagoma della paramontura (azzurra, «DF»)
6. p17 Sagoma del davanti dei pantaloni «palazzo» (azzurra, linea «DF», «Pantalone 1c davanti»)
7. p18 Prima, seconda, terza fase e mappa per il dietro (stesse scritte, una per figura)
8. p18 Sagoma del dietro («DF», «Pantalone 1c», «dietro»)
9. p18 Sagoma della paramontura
10. p18 Sagoma dei passanti («DF»)

## Colori e spessori (campionati dai pixel)
- Tracciati grigi: `#9a9a9a`, larghezza 2 px (p17) / 1,3 px (p18), scelta per avere lo stesso «inchiostro» dell'originale sfumato.
- Rosso tratteggiato: `#ee6e76`; larghezza 1,5–2,7 px; trattino/pausa misurati: p17 ≈ 10,2 / 9–10 px, p18 ≈ 7 / 6–7 px.
- Sagome: riempimento `#5bc5f2` (91,197,242) con bordo grigio-azzurro `#8fa3ad` (2 px p17, 1,4 px p18). Linee interne «DF» `#5fa5c2` (4,2 px p17, 2,8 px p18).
- Scritte: grigio o celeste misurati sulle lettere (celeste ≈ `#4dcaf2`…`#88dbf6`, grigio ≈ `#93959b`…`#aaa9aa`); testi sulle sagome bianchi.

## Scritte riportate
(posizione = origine del testo sul viewBox della singola pagina: x, y della linea di base; p18 è senza l'offset 1620)

| Figura | Testo | Posizione (x, y base) | Colore |
|---|---|---|---|
| p17 prima fase | D · A · B · E · C | (154,83) · (237,64) · (270,89) · (343,64) · (266,148) | grigio |
| p17 prima fase | F · G · H | (145,967) · (260,953) · (364,963) | grigio |
| p17 prima fase | Prima fase di trasformazione | (64,1007) | grigio |
| p17 seconda fase | D · «A B» · E · C | (823,83) · (885,70) · (993,70) · (926,178) | D, E celeste; «A B», C grigio |
| p17 seconda fase | F · G · G1 · H | (733,959) · (846,970) · (976,968) · (1101,953) | celeste |
| p17 seconda fase | Seconda fase di trasformazione | (718,1007) | grigio |
| p17 terza fase | G · G1 | (1315,946) · (1461,945) | celeste |
| p17 terza fase | Terza fase di trasformazione | (1213,1012) | grigio |
| p17 mappa | D · E · D1 · E1 | (1876,73) · (2020,61) · (1856,118) · (2053,102) | celeste |
| p17 mappa | Mappa di trasformazione / per ottenere la paramontura | (1803,1012) / (1783,1043) | grigio |
| p17 paramontura | DF (ruotato −90°) · Sagoma della / paramontura | (1149,1277) · (1071,1397) / (1074,1439) | bianco · grigio |
| p17 davanti | DF (ruotato) · Pantalone 1c · davanti | (2400,739) · (2486,942) · (2522,1011) | bianco |
| p17 davanti | Sagoma del davanti / dei pantaloni "palazzo" | (2325,1359) / (2303,1406) | grigio |
| p18 prima fase | D · A · B · E · C · F · G · H | (634,899) (660,904) (678,907) (744,919) (675,977) (591,1492) (657,1494) (722,1494) | grigio |
| p18 seconda fase | D · AB · E · C · F · G · G1 · H | (942,899) (966,904) (1040,902) (985,980) (898,1492) (963,1495) (1055,1487) (1130,1466) | D,E,F,G,G1,H celeste; AB, C grigio |
| p18 terza fase | G · G1 | (1289,1495) · (1380,1487) | celeste |
| p18 mappa | D · E · D1 · E1 | (1594,907) (1691,910) (1580,935) (1711,938) | celeste |
| p18 didascalie | Prima / Seconda / Terza fase di trasformazione; Mappa di trasformazione / per ottenere la paramontura; Sagoma del dietro; Sagoma della / paramontura; Sagoma dei / passanti | (533,1551) (860,1551) (1198,1551); (1541,1526)/(1527,1550); (1924,1526); (2131,971)/(2132,994); (2199,1489)/(2212,1512) | grigio |
| p18 sagome | DF (ruotato, ×3: dietro, paramontura, passanti) · Pantalone 1c · dietro | (1966,1158) (2178,936) (2250,1297) · (1975,1225) · (2008,1253) | bianco |

Le scritte hanno dimensione dedotta dall'altezza delle maiuscole dell'originale e larghezza adattata con `letter-spacing` (l'originale è un carattere con grazie più largo di Figtree). Tutte le sigle sono identiche a quelle del PDF.

## Scarti misurati (4×, px)
Metodo: SVG rasterizzato con cairosvg a 2880×3240, scheletro dei tracciati grigi dell'originale confrontato con lo scheletro del render (distanza minima nei due sensi). Il «pavimento» di misura, per la quantizzazione dei pixel, è ≈ 1 px. Risultati completi in `work_capo4/verifica_out.txt`.

| Figura | Scarto max (tutto) | Scarto max (esclusi 6 px da estremi/incroci) | p99 | medio |
|---|---|---|---|---|
| p17 prima fase | 3,00 | 1,00 | 1,00 | 0,24 |
| p17 seconda fase | 2,00 | 1,41 | 1,00 | 0,27 |
| p17 terza fase | 3,16 | 1,41 | 1,00 | 0,30 |
| p17 mappa paramontura | 2,00 | 2,00 | 1,00 | 0,29 |
| p18 prima fase | 4,00 | 1,00 | 1,00 | 0,36 |
| p18 seconda fase | 2,83 | 1,00 | 1,00 | 0,33 |
| p18 terza fase | 1,41 | 1,00 | 1,00 | 0,39 |
| p18 mappa paramontura | 2,00 | 2,00 | 2,00 | 0,41 |
| p17 linea DF interna (davanti, paramontura) | 2,24 | 1,00 | 1,00 | 0,24 |
| p18 linea DF interna (dietro) | 2,24 | 1,00 | 1,00 | 0,16 |
| p17 contorni azzurri | 3,00 | — | 2,00 | 1,25 |
| p18 contorni azzurri | 2,24 | — | 2,00 | 1,09 |
| p17 rette rosse tratteggiate (pixel rossi dalla retta) | 1,67 | — | 1,33 | 0,54 |
| p18 rette rosse tratteggiate | 1,09 | — | 0,91 | 0,43 |

Lettura: le rette stanno entro 1,5 px quasi ovunque (p99 = 1 px). Fuori tolleranza di 1,5 (rette) restano solo punti in cui lo scarto raggiunge 2–4 px agli estremi dei tratti, agli incroci (dove lo scheletro dell'originale sfumato si deforma) e nelle due curve esterne delle mappe (2,0 px, entro la tolleranza delle curve). Il contorno azzurro ha medio ≈ 1,1–1,3 px perché l'originale ha il bordo sfumato su ~5 px e il confronto è fra soglie di colore diverse: non è un errore di posizione.

## Difetti trovati e corretti
- Tracciati: i tratti corti agli incroci venivano scartati → buchi nella linea in alto della terza fase (p17) — corretto.
- Cammini chiusi: perdevano l'ultimo tratto → corretto.
- Riprese A–B–C (p17 e p18): l'originale ha tre rette quasi sovrapposte (sinistra, centro, destra) che lo scheletro fonde; ridisegnate a mano da profili di intensità riga per riga.
- Linee interne «DF» nelle sagome azzurre: l'originale è azzurro più scuro, non grigio; estratte con soglia sul canale blu.
- Tratteggi rossi: individuazione dei trattini deboli, assegnazione ai due rami e fase unica a partire dal vertice C (come nell'originale, dove il primo trattino è comune).
- Rette «a scalini»: raddrizzate con adattamento ai minimi quadrati; curve lisciate (σ 2,5 px) e riapprossimate con tolleranza 0,5–0,9 px.
- `textLength` non è supportato da cairosvg: si usa `letter-spacing` calcolato.

## Seconda tornata (dopo `capo4_verifica.md`)
Corretto: (1) linee tratteggiate «G» p18 fasi 2 e 3 prolungate fino a y=1478 (locale); (2) gamba sinistra della ripresa A–C p17 portata a x≈250 per y≥114; (3) linea di piega delle paramontura p17 e p18 ora segmento pieno alto quanto la sagoma, spigoli delle sagome ricavati dall'intersezione delle rette dei lati (angolo basso destro p17 migliorato); (4) forbici: anelli ≈ 7 px, fulcro 4 px più in alto, lame più divaricate; (5) angolo D p18 fase 2: l'uncino non c'è più, resta lo spigolo leggermente arrotondato (≈1–2 px); (6) p18 tratto di 8 px e primo trattino che parte da C (sfasamento residuo ≲3 px); p17 rette entro 1,67 px (fase dei trattini non riallineata: può restare sfalsata fino a ≈2–3 px); (7) virgolette di «palazzo» dritte («"palazzo"», come dubbio); «Pantalone 1c» più piccolo (−12%) e bianco leggermente smorzato (#f2faff).
Non ricontrollato da un agente separato dopo queste modifiche.

## Difetti residui / cose non verificate
- **Forbici** (p17 e p18): simbolo ridisegnato a mano (2 rette e 2 anelli); posizione giusta, forma indicativa; escluse dal confronto numerico.
- **Riprese A–B–C**: ridisegnate a mano dai profili; escluse dal confronto numerico automatico (nel confronto la zona è mascherata), controllate solo a vista.
- Bordo grigio-azzurro delle sagome: colore e spessore stimati (l'originale è sfumato), non misurati con precisione.
- Scritte: confronto fatto a vista e con la sovrapposizione di inchiostro (`work_capo4/diff.png`), **non** misurato in px; il carattere è Figtree, quindi l'aspetto delle lettere (non posizione né testo) cambia rispetto all'originale con grazie.
- Scritte sotto i 22 px: sulla p17 le sigle sono 23–26 px; sulla p18 le figure sono più piccole (scala ≈ 0,7) e le sigle sono 14–17 px, le didascalie 18–20 px, il testo bianco 14–17 px: riprodotte alla dimensione dell'originale, non ingrandite.
- Dimensione dei punti più sottili/sfumati del PDF (raster 110–250 ppi): l'incertezza reale sulla posizione delle linee è ≥ 1 px a 4×.
- Non ho aperto l'SVG in un browser: solo cairosvg.

## Dubbi sulle scritte
1. p17 mappa: la «E» in alto (2020, 61) nell'originale è alta 13 px invece di 16 (sembra tagliata dall'immagine). Riprodotta intera ma più piccola; stessa cosa sulla «E» della p18 non verificata.
2. p17 sagoma del davanti: virgolette di «palazzo» incerte per la sfocatura; ora uso quelle dritte (\").
3. p17 seconda fase: «A B» con uno spazio; sulla p18 «AB» senza spazio (come nelle originali).
4. Scritte di p18: le lettere delle figure sono molto piccole (11–12 px) e sfocate; ho assegnato le sigle dalla figura p17 corrispondente e dalla posizione (D, A, B, E, C, F, G, H; G1; D1; E1). «H» della seconda fase p18 è in alto a destra rispetto a G1 come nell'originale.
5. Colore delle sigle: nella prima fase G e H sono grigie, nelle altre celesti; riportato come rilevato dai pixel (non so se sia voluto dalla prof).

## Come rigenerare il confronto
```
cd /tmp/claude-0/s/307415663868/scratchpad/work_capo4
python3 assemble.py > /dev/null     # rigenera ../wt/figure/capo4.svg dai pixel di ../w/hi-17.png e hi-18.png
python3 verifica.py                 # rasterizza (render.png) e stampa gli scarti
python3 compare.py                  # diff.png / diff17.png / diff18.png (rosso: solo originale, blu: solo SVG, grigio: entrambi)
```
Script: `assemble.py` (montaggio), `build.py`, `trace.py`, `refine.py` (estrazione e raddrizzamento), `lab.py`/`blue.py` (rilievo scritte e sagome), `verifica.py` (misure).
