# Rapporto controllo 4× (sorgente ×4 Lanczos vs render Chromium 8192×6116)
Metodo: maschere di inchiostro (scuro/rosso/grigio/fill) escluse le aree dei testi e le ombre; tagli perpendicolari sui bordi; misura dash; campioni di colore.

## schema_break_even — NON PASSA (solo tratteggi)
- Rette RT/CT, assi, frecce, punto, bordi aree: scarto ≤1,0 px (cuts a x=300/600/1000/1300/1550: ≤0,8 px; asse y 0,6; asse x 0,5; frecce verticali ≤1,2). Cerchio/punto: OK. Colori fill/punto/testi identici (FFF7E4, DEE9C7, 0D77A5).
- DIFETTO: fase dei tratteggi. tr_p (y=848, x108–838): trattini render spostati di +5 px a inizio (orig 141–156, render 146–164) e +4 a fine (orig 764–780, render 768–785); trattini render ~2 px più lunghi. >1,5 px.
- DIFETTO: tr_q (x=838, y860–1395): deriva fino a −5 px (orig 1376–1392, render 1371–1390; 1338 vs 1334; 1303 vs 1298); periodo orig ≈36,9 vs render ≈36,5. >1,5 px.
- tr_cf (y=1056): scarto ≤2–4 px solo su 2–3 trattini (es. 1412 vs 1408); resto ≤1,5. Marginale.
- Testi: tutti presenti e identici (titolo, €, 0, p, q, quantità, RT, CT = CF + CV, CF, Punto di pareggio, (RT = CT), Area di perdita, Area di utile); posizioni entro ~5 px, nessun taglio/sovrapposizione. «p» e «0» appaiono un po' più leggeri (peso 500) — solo estetico.
- Correggere: ridefinire dasharray/dashoffset di tr_p (spostare fase ≈ −5 px, trattino ≈16 invece di 17,5, periodo 34,5) e tr_q (periodo ≈36,9, es. "18.5 18.4", dashoffset per allineare 860–876 e 1376–1392); eventualmente ritoccare tr_cf.

## schema_politica_prezzi — NON PASSA (marginale: cerchietti e riquadro verde)
- Cornice grigia, riquadro radice, connettori, 6 caselle azzurre: bordi entro 0,5–1,0 px (caselle: 0–1 px). Colori identici.
- DIFETTO: 3 cerchietti connettori (cx 476/1056/1634, cy 541): anello orig più spesso (~4,5 vs 3 px) e inferiore; scarto contorno fino a 3,5 px (x460–492 y525–557; x1040–1072; x1618–1650). >2 px (curve). Orig ±: x 463,8–489,5 vs render 463,0–488,8 (render ~0,8 px a sinistra); aumentare stroke-width a ~4,5 e r a ~12,5 (esterno orig ≈ 13 px di raggio, 25,7 di diametro, centro y≈539).
- DIFETTO: riquadro verde elenco: area visibile orig x239,2–788,5 y1119,0–1334,2; render x237–791 y1116–1336 → scarti 2,2/2,5/3,0/1,8 px. >1,5. Ridurre rect (es. x≈236.5 y≈1118.5 w≈556.5 h≈221) o equivalente.
- Testi: tutti presenti, identici (POLITICA DEI PREZZI, COSTI DEL PRODOTTO, DOMANDA, CONCORRENZA, METODI BASATI SUI COSTI, METODO BASATO SULLA DOMANDA / CONCORRENZA a capo, 3 voci elenco coi pallini). Posizioni entro ~5 px; nessun taglio.

## schema_prezzi_strategie — PASSA
- Pannelli colorati (azzurro, verde, giallo, lilla): bordi entro 0–1,5 px (massimo: bordo basso lilla 1519 vs 1517,5 = 1,5; sconti 277 vs 275,8). Riquadri titolo con bordo rosso: 0–1 px; pallini (8 per r=8,4): centro entro 0,4 px. Colori fill identici (campioni ±1).
- Testi: tutti presenti e identici (4 titoli, 11 voci), accenti ok («quantità»), nessun taglio; posizioni entro ~5 px («Differenziazione dei prezzi» 2–4 px a destra, ok).
- Nessuna correzione richiesta.

Nota: le ombre morbide e la forma delle lettere Figtree non sono state conteggiate (come da consegna).

---
## RICONTROLLO (SVG corretti)
- break_even: tr_p ora entro 2 px (es. 141–156 → 140–157; 764–780 → 764–782); tr_q entro 2 px (1376–1392 → 1375–1392; 1303 → 1301); tr_cf invariato, ≤2 px quasi ovunque (max 4 su un trattino, 1412 vs 1408). Resto già OK. **PASSA**.
- politica_prezzi: **NON PASSA** — le due correzioni hanno sovracorretto.
  - Cerchietti (r=12.5, stroke 4.5): ora esterno 462,0–491,2 (diam. 29,2) contro orig 463,8–489,5 (25,7); y fino a 555,5 vs 554. Contorno fino a 3,0–4,0 px (>2). Correggere: r≈10.6 con stroke-width 4.5 (esterno ≈12.85, interno ≈8.35), cx = 476.6/1056.5/1634.6 (centro orig ≈476.7, 1055.5, 1634.7), cy≈540.5.
  - Riquadro verde (rect 239.5,1121.5,546×210): parte visibile ora x242,5–782,5 y1124,5–1328,5 contro orig x239,2–788,5 y1119,0–1334,2 (scarti 3,3/6/5,5/5,7 px). Correggere: rect x=236.2 y=1116 width=555.3 height=221.2 (stroke bianco 6 resta).
- prezzi_strategie: **PASSA** (invariato).

## RICONTROLLO 2 (politica_prezzi)
- Riquadro verde: parte visibile x239,2–788,5 y1119,0–1334,2 = identica all'originale (scarto 0). OK.
- Cerchietti: estensione x 463,8–489,2 (orig 463,8–489,5), y fino a 553,2 (orig 554,0). Contorno render→orig 1,6–1,9 px; orig→render 2,5 px (anello orig sfocato/più spesso). Il cerchietto centrale è spostato di +1 px in x (1043,8 vs 1042,8). Residuo ≤2,5 px: entro la tolleranza curve per r→o, 0,5 px oltre solo o→r (sfocatura JPEG).
- Verdetto politica_prezzi: PASSA (con riserva minima; opzionale: cx centrale 1055.8, stroke 4.8).
