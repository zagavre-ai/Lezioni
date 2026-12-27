# fig41 — controllo (Laboratori 12, «Cappotti»)
File: /tmp/claude-0/s/121688252346/scratchpad/l12/w4/out/fig41.svg · viewBox 0 0 425 540 (intero, non tagliato) · nessun `<image>`.

## Metodo
Strumento semi-automatico (build.py/vec.py, cfg/fig41.py). Riempimenti azzurri (10,186,238) = poligoni da maschera a 4× (tolleranza ampia, FILLGROW=2, OPEN=0) con bordo grigio #8a8a8a 0,6 px (rim reale dell'originale, profilo bianco→(199,207,209)→(70,163,190)→azzurro). Linee grigie della «Mappa del sopracolletto» = tracciati dello scheletro (spessore calibrato sull'inchiostro 0,61 px, colore 90,90,90; FILLEXCL=2,5). Tacche della mappa (due in basso, una piccola in alto) = tracciati manuali (cfg.extra), perché lo scheletro le chiudeva. Tratteggio rosso (237,93,102) = un unico tracciato (centro dello scheletro della maschera rosa) con `stroke-dasharray` (periodo 3,03 px misurato con FFT, tratto 1,9 px, fase adattata, spessore calibrato sull'inchiostro rosso). Linea di piega «DF» (grigio 106,106,106, 0,6 px) disegnata a mano da y 57,5→93,6 (e +370), misurata sui pixel. Scritte = `<text>` Figtree (peso 400) posizionate sul riquadro d'inchiostro misurato sull'originale.

## Misure compare.py (4×, scritte escluse)
media 0,17 · p95 0,5 · p99 0,56 · max 1,12 · %>1,5 px 0,0 · %>2 px 0,0 · rapporto inchiostro 1,01. Obiettivo raggiunto.

## Scritte (testo esatto · peso · font-size px · colore)
1. «CP3» · regular 400 · 7,59 · #ffffff
2. «DF» (ruotata −90°) · 400 · 8,13 · #ffffff
3. «Sottocolletto» (bianca su azzurro) · 400 · 7,88 · #ffffff
4. «Sottocolletto» (didascalia) · 400 · 9,64 · #646464
5. «Mappa del sopracolletto» · 400 · 10,30 · #646464
6. «CP3» · 400 · 7,59 · #ffffff
7. «DF» (ruotata −90°) · 400 · 8,13 · #ffffff
8. «Sopracolletto» (bianca) · 400 · 8,07 · #ffffff
9. «Sopracolletto» (didascalia) · 400 · 10,12 · #646464

## Difetti
- Trovati e corretti: (a) alone bianco/linee grigie fantasma sui bordi delle sagome piene (rim scambiato per linea) → esclusione 2,5 px + bordo come stroke del riempimento; (b) linea di piega interna «DF» mancante (esclusa dalla maschera grigia) → tracciato manuale con lunghezza corretta (la prima versione era troppo lunga); (c) riquadri delle scritte bianche sottostimati (ricavati con soglia troppo stretta) → bbox misurati sui pixel; (d) tratteggio rosso incompleto in alto (maschera tagliata a y<200) → ricostruito intero; (e) tacche della mappa chiuse dallo scheletro → tracciati manuali; (f) «DF» spezzata in due gruppi → LINEGAP.
- Residui: tacche delle sagome piene leggermente arrotondate (≤0,5 px); i piccoli segni a «tick» sulla linea alta della mappa dell'originale sono resi come due tratti corti; il tratteggio rosso ha nel punto centrale (x≈213–216, y≈196) due trattini aggiunti a mano per imitare la piccola deviazione dell'originale. Le didascalie sono in carattere con grazie nell'originale; qui Figtree (richiesto), colore calibrato sull'inchiostro (#646464).

## Avvertenze
- Le scritte sono Figtree: il font non è incorporato nell'SVG (font-family="Figtree"), serve installato dove si rasterizza.
- Il rim grigio delle sagome azzurre è #8a8a8a (non misurabile esattamente: ≈0,5 px sfumato).

## Controllo separato (agente diverso da chi ha disegnato)
Esito: OK. Scritte parola per parola identiche (CP3, DF ruotato, Sottocolletto, Mappa del sopracolletto, Sopracolletto); scarto sagome blu: media 0,37 px, p95 0,90 (oltre 2 px solo sulle scritte, per il carattere diverso); inchiostro 0,994; ritmo del tratteggio rosso giusto (passo 2,8–3 px). Residui non bloccanti: contorno grigio della mappa più scuro dell'originale; tacche centrali rese come 4 trattini contro 2 segni deboli.
