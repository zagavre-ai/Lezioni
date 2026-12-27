# Controllo 2 · capi 8 e 9 (overlay 4x, ingrandimenti a 3–9x)

Metodo: `t/confronta.py` + ritagli ingranditi; colori e conteggio trattini rosa su orig e render. viewBox intero in tutte e tre le figure.

## capo8 (pag. 31) — NON PASSA (residuo piccolo, 3–5 px)
Verificati e corretti: forbici (4, nessun uncino), gradino prima fase (residuo ~2 px), linea centrale terza fase (singola, 1 sola linea fino al punto di biforcazione), spessore linee, sagoma azzurra (#5cc4f1 come l'originale), DF e «Pantalone 1g».
Residui:
- Terza fase, piega destra in basso: gradino obliquo sulla linea destra ≈ 4 px laterali a vb (1011–1015, 864–869). Nell'originale la linea scende dritta e le due linee della piega si fondono piano; l'SVG ha una V con raccordo a scalino.
- Terza fase, piega sinistra in basso: stesso gradino ≈ 5 px a vb (1073–1078, 873–876), più un uncino di ~2 px a vb (1070, 866) sulla V sinistra.
- Prima fase, giunzione diagonale/verticale destra: piccolo scalino ≈ 2 px a vb (294, 672).
- Seconda fase: V in basso ok (scarto ≤1 px, microscalino 0,5 px a vb (524, 781)).
Nulla manca, nulla in più. Curve e rette per il resto ≤2 px (la frangia rossa lungo tutti i profili è solo blur dell'originale).

## capo9 (pag. 34, davanti) — PASSA (con nota minore)
Verificati: filo DF della sagoma presente fino in alto (nel taglio della pince, come l'originale); pince della sagoma lunga come l'originale (apice ok); tratteggi rosa #ef8890 w1,86: colore e spessore equivalenti (somma larghezza 312 vs 331, picco 103 vs 110); numero di trattini: 112 SVG vs 126 orig, i 14 «in meno» sono tutti frange di testo (B1, Sagoma, Mappa…); nessun trattino senza corrispondente a ≤6 px. Etichette A1 C1 D E in azzurro come l'originale. Linee grigie ok.
Residuo minore: pince della mappa, bordo sinistro – piccolo zig/gradino ≈ 2–2,5 px dove incrocia la linea B, a vb (273, 119); anse del bordo destro ≤1 px. Entro tolleranza accettabile.
Testi: scarto ≤1,5 px (baseline di «Mappa di trasformazione» +1,5 px circa, accettabile; carattere diverso → differenze di glifo ≤3 px).

## capo9_dietro — PASSA
Verificati: «Pantalone 1h» ora della larghezza giusta (inizio/fine coincidono ≤2 px); baseline di «Mappa di trasformazione» e «dell'orlo» entro ~1,5 px; 135 trattini SVG vs 151 orig (i mancanti sono frange di testo; nessun trattino senza corrispondente); tacche «A⊢» e «⊣C» presenti; DF ×2 ruotati ok; pince ok (apice e prolungamento linea B).
Residui minori (≤2 px): piccola scheggia sul bordo sinistro della gamba dove inizia il tratteggio, vb (≈190, 490); in «per risvolto» le lettere centrali «svolt» sono spostate ~4 px a destra rispetto all'originale (inizio e fine parola coincidono: effetto del font diverso con textLength).

## Tabella scritte
| Figura | Originale | SVG | ok |
|---|---|---|---|
| capo8 | Prima fase / di trasformazione | Prima fase / di trasformazione | sì |
| capo8 | Seconda fase / di trasformazione | idem | sì |
| capo8 | Terza fase / di trasformazione | idem | sì |
| capo8 | Sagoma del davanti / e del dietro | idem | sì |
| capo8 | DF (verticale, 90° antiorario) | DF rotate(-90) | sì |
| capo8 | Pantalone / 1g | Pantalone / 1g | sì |
| capo9 | A, A1, B, B1, C, C1, D, E (A1 C1 D E azzurri) | idem, stessi colori | sì |
| capo9 | Mappa / di trasformazione | idem | sì |
| capo9 | Sagoma del davanti | idem | sì |
| capo9 | DF (rotato) | DF rotate(-90) | sì |
| capo9 | Pantalone 1h / davanti | idem | sì |
| capo9_dietro | A, A1, B, B1, C, C1, D, E | idem | sì |
| capo9_dietro | Mappa di trasformazione | idem | sì |
| capo9_dietro | Sagoma del dietro | idem | sì |
| capo9_dietro | Sagoma dell'orlo / per risvolto | idem | sì |
| capo9_dietro | Pantalone 1h / dietro | idem | sì |
| capo9_dietro | DF (×2: sagoma e orlo) | DF ×2 rotate(-90) | sì |

Non verificato: il carattere (originale a grazie, SVG in Figtree con textLength) — differenza di glifi inevitabile; nessun controllo a «millesimo» oltre il blur dell'originale.
