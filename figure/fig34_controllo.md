# fig34 — Sagome del colletto del cappottino a trapezio (778×269)
**Metodo.** SVG vettoriale, viewBox 0 0 778 269, nessun `<image>`. Sagome: contorno esterno e contorno interno ricavati dai pixel a 4× (maschere levigate, spigoli conservati) e disegnati come poligoni: fondo azzurro chiaro #9edaf6 (158,218,246), banda azzurra #07a0e4 (7,160,228) come anello a regola pari-dispari, contorno scuro esterno #0a2a44 e interno #3f6178 (spessore 0,6 px, misurati dai pixel). Linee centrali verticali (2): tracciati #1b4459 spessore 0,85 con il piccolo gancio finale. 8 tacche (4 per sagoma) ridisegnate a mano da misure sui pixel (feritoia bianca + bordo scuro 0,9 px). 3 pallini arancioni (cerchi r 2,35, #ef7d25). Titolo e 3 righe dell'elenco come `<text>` Figtree adattato al riquadro d'inchiostro dell'originale.
**compare.py** (scritte escluse): media 0,17 · p95 0,35 · p99 1,50 · max 8,5 · %>1,5 px 0,90 · %>2 px 0,68 · rapporto inchiostro 0,96.
**Scritte** (tutte `<text>`, font-family Figtree):
1. «SAGOME DEL COLLETTO DEL CAPPOTTINO A TRAPEZIO» — titolo arancio #ef7d25, ExtraBold 800, 14,13 px
2. «Si ricopiano le sagome del sottocolletto e del sopracolletto.» — Regular 400, 14,38 px, #3d353d
3. «Si aggiunge 1 cm di cucitura lungo tutto il perimetro della sagoma del sottocolletto e del sopracolletto.» — Regular, 14,70 px, #3d353d
4. «Si riportano le due tacche del centro dietro e le due di attaccatura alla spalla del cappottino.» — Regular, 14,75 px, #3d353d
(+ 3 pallini elenco arancioni, non testo).
**Difetti trovati/corretti.** Il metodo generico lasciava un alone scuro spesso lungo i bordi, perdeva la linea centrale e riempiva l'interno della seconda sagoma: sostituito con contorni specifici. Tacche arrotondate dalla levigatura: ridisegnate. Angoli arrotondati: levigatura che conserva gli spigoli (soglia 22°).
**Residui / avvertenze.** %>2 px 0,68 (obiettivo <0,5): sono deviazioni di 1–2 px distribuite lungo il bordo esterno delle sagome (l'originale ha un alone JPEG sfumato). Font Figtree al posto del serif originale: stesse lettere, stessa posizione e larghezza del riquadro, ma forma delle lettere diversa (inevitabile). Colore del testo elenco #3d353d è il più scuro misurato (l'originale ha frange cromatiche da rendering a sottopixel). Le scritte non sono nel conteggio delle misure.

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Contorno scuro: media 0,09 px, p99 1,03, max 1,5, 0% oltre 2 px. Titolo e le 3 voci dell'elenco presenti per intero, identici. Tutte le 5 tacche e i due diritto filo presenti. Residui non bloccanti: tacche rettangolari (nell'originale a U), contorno un po' più chiaro dell'originale, diritto filo più scuro e con uncino, bordo alto leggermente ondulato (≤1,5 px).
