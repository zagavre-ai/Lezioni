# capo4 – verifica separata (misure rifatte a 4×: cairosvg 2880×3240 vs hi-17/hi-18)

ESITO: NON OK (difetti minori, nessuno strutturale; figura p18 completa, nulla fuori dal ritaglio y>=870)

## Struttura
- XML valido, viewBox 0 0 2880 3240, nessun <image>, nessun clip-path. Tutte le figure p18 hanno y>=887 (originale: nessun inchiostro tra y=840 e 886 nelle colonne 500-2500) -> nessuna figura tagliata.
- Scritte: 72 <text>, tutte presenti e identiche (lettere D A/AB B E C F G H G1 D1 E1, didascalie, DF x4, "Pantalone 1c davanti/dietro"); nessuna in più. Colori G/H p17: fase1 grigie, fasi 2-3 celesti = originale (il mismatch G/G1 fase 3 è rumore del rilevatore, verificato a vista).

## Difetti
1. [MEDIA] p18, tratteggi rossi fase 2 e 3, linee "G" (x≈975→962 e 1300→1287; y 1466.5 nel SVG, p18 locale): finiscono ~12-13 px (un tratto) prima dell'orlo (originale arriva a y≈1478/1480 locale, +1620 nel SVG). Le linee G1 arrivano. Correggere y2 a ≈1478.
2. [MEDIA] p17 fase 1, ripresa A–C, gamba sinistra, (245.5,114)→(247.5,126): nell'originale a y≥114 le due gambe si fondono sull'asse x≈250; nel SVG la sinistra resta a 245-247.5: scarto ≈4,5 px (limite 1,5). Resto della ripresa entro 1 px.
3. [BASSA] Rette/curve: a 4× scheletro-su-scheletro p95 ≈1,9-2,3 px, massimi locali 3,3 px (p17 sagoma davanti: bordo destro (2546-2623,109-324) e (2382,717)-(2411,735) ), contorno davanti IoU 0,988, max 3,3 px. L'originale è sfocato (bordo ±1 px) quindi non si può dimostrare il rispetto stretto di 1,5/2 px; rette ~1,9 px.
4. [BASSA] Forbici p17/p18: SVG con anelli grandi (~10 px) e fulcro ~4 px più in basso; nell'originale occhielli piccoli (~7 px), lame più divaricate. Posizione e ingombro ok (±3 px).
5. [BASSA] Paramontura p17 (1070-1275,1240-1300) e p18 (2090-2190,920-945): nell'originale la linea di piega è un segmento pieno alto quanto la sagoma, nel SVG solo un trattino corto accanto a "DF"; spigolo basso destro p17 scarto ≈3 px (IoU 0,76-0,85 per il bordo, non per l'area).
6. [BASSA] Virgolette «palazzo» (p17 2303-2690,1372-1418): nell'originale paiono dritte ("…") a 4×, il SVG usa curve “…”. Non determinabile con certezza (sfocatura).
7. [BASSA] Font: l'originale usa un carattere con grazie (slab), il SVG Figtree; testo identico, forma diversa (scarto lettere fino a 9 px). Pantalone 1c: bianco più pieno e un po' più grande rispetto all'originale.
8. [BASSA] Tratteggi p17: fase dei tratti sfalsata fino a 2,9 px (passo 20,1 ok, spessore ok ~4 px); posizione linee entro 1,5 px. p18: passo 13 px, spessore 3 px, tratti ~7 contro 8 originali; colore #ee6e76 ok. Primo tratto sotto C: l'originale parte pieno a C, il SVG con un vuoto di ~4-13 px.
9. [BASSA] p18 fase 2, angolo D in alto a sinistra: piccolo uncino nel SVG assente nell'originale (~3 px).

## Non verificato
- Spessori/colori dei grigi solo a campione (confronto per soglia, originale sfocato).
- Confronto lettera per lettera dei glifi (fonts diversi) fatto a vista sui ritagli, non per OCR.
- Mappe di paramontura (scarto 2 px): contorno entro ~3 px, non dimostrato ≤2 px per sfocatura.

## Ricontrollo (controllore separato, SVG 15:56, render cairosvg 2880×3240 vs hi-17/hi-18, ritagli affiancati 3–12×)
ESITO: OK con residui minori (nessuno strutturale). XML valido, 0 <image>, nessuna figura p18 sopra y=870 (il bordo alto p18 resta pulito; nessun ritaglio tagliato).
Verifiche richieste:
1. Tratteggi «G» p18 fasi 2-3: y2=1478 ora. RISOLTO nella geometria; resta che l'ultimo tratto cade in un vuoto: visibile ~3,5 px (fase 2) e ~5 px (fase 3) prima dell'orlo, l'originale tocca. Residuo ≤5 px.
2. Ripresa A–C p17 fase 1: gambe fuse sull'asse x≈250 per y≥114, con un minuscolo nodo a C. RISOLTO.
3. Paramontura p17 e p18: linea di piega ora segmento pieno alto quanto la sagoma; vertice basso destro p17 coincide (<2 px). RISOLTO. Residuo: lieve spigolo extra sul bordo basso (~1-2 px).
4. Forbici p17/p18: lame e posizione ok (±3 px); anelli ancora un po' più grandi e ~3 px più in alto dell'originale (p17). Residuo stilistico.
5. Uncino D p18 fase 2: uncino sparito, ma l'angolo è arrotondato (raccordo ~3 px) invece che netto. PARZIALE.
6. Tratteggi: p17 spessori 2,4/2,7 px, passo ~20 px ok; p18 1,6-1,8 px, passo 13 px ok. Fase dei tratti non rimisurata al pixel (era ≤2,9 px).
7. Virgolette «palazzo»: l'originale ha virgolette DRITTE ("), il SVG ora usa " dritte: RISOLTO. «Pantalone 1c davanti/dietro»: testo identico, dimensione ora coerente; resta carattere sans (originale slab).
Misure generali: distanza inchiostro SVG↔originale p95 = 1,0 px su entrambe le pagine; sopra 3 px solo nelle lettere/scritte (font Figtree vs slab, fino a 8 px sui glifi) e in D1 p17 (bordo sinistro leggermente curvo, ≤3 px). Rette/curve ≤1,5/2 px come p95; i massimi locali su sagoma davanti p17 (fino 3,3 px) restano come nel primo controllo.
Scritte: testo identico a quello dell'originale, lettera per lettera a vista sui ritagli (G, G1, D1, E1, DF, didascalie); non per OCR. Nessun logo/estraneo aggiunto (il logo Telesio in basso a destra di p17 dell'originale è fuori figura, non riprodotto: voluto).
Non verificato: fase esatta dei tratti, spessori/grigi solo a campione, forma dei glifi (font diverso), forbici al dettaglio degli occhielli.
