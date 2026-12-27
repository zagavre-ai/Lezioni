# Controllo indipendente SVG vs raster (figure 15 e 16)
Controllore: non ha disegnato. Render Chromium 1:1 (stessa dimensione dei raster), cartella ctl/. Gli SVG non sono stati modificati.
`grep -c '<image|base64'` -> 0 in entrambi (nessun raster incorporato). Testi presenti: image15 «Dis. 2», «Dis. 3»; image16 «Dis. 4».

Metodo: inchiostro = luminanza < 110 (scuro) e < 160; distanza euclidea (distance transform) tra gli insiemi; % di inchiostro dell'originale entro 2/4/8 px dal renderizzato (A->B) e viceversa (B->A); scarto del colore medio per zona (griglia 3x4); blob di inchiostro a >4 px.
Soglie CLAUDE.md §8: rette ≤1,5 px, curve ≤2 px.

## image15 (3416x1248) — NON CONFORME
- Inchiostro soglia 110: A->B entro 2 px 48,8% / 4 px 62,7% / 8 px 76,0%; B->A 44,3% / 57,9% / 73,2%. Meno della metà dell'inchiostro è entro 2 px: tolleranza non rispettata.
- Differenza media assoluta RGB 11,9 (su 255). Colore medio globale quasi uguale (ΔRGB ≤0,5), ma per zona: centro-destra (figura Dis. 3, vestito) Δ 14,3 e 12,6; basso x2 Δ 6,9.
- Difetti (zona, entità):
  1. Dis. 3, cilindro/tamburo: nel render è spostato/riscalato (bordo sinistro e base diversi di decine di px; blob x 160–879, y 202–1002) e il bordo superiore ellittico non coincide.
  2. Dis. 3, figura e tessuto drappeggiato (blob x 2580–3042, y 130–1138, ~33 mila px di inchiostro discordante >4 px): sagoma del vestito, piegoline e orli diversi; la capigliatura è disegnata in altra forma (riccioli rivolti dall'altro lato rispetto all'originale, scarto >50 px); spilli sul braccio diversi.
  3. Dis. 2, figura (x 885–1369, y 99–959): sagoma, collo/volto e capigliatura diversi; pieghe scure del vestito (blob 9235 px) non corrispondenti; volto diverso (tratti e profilo).
  4. Dis. 2, rettangolo: posizione compatibile, ma ombreggiatura/nuvolosità del raster (grigi) assente (campitura piatta).
  5. Etichette: «Dis. 3» è più piccola e in posizione diversa dall'originale (scarto di alcune decine di px e corpo più piccolo); «Dis. 2» corpo/posizione leggermente diversi. Testo identico, resa non identica.
  6. Colori: tessuto più dorato/uniforme del beige-grigio originale nelle zone di drappeggio (Δ fino a 14).
- Entro tolleranza: solo tratti isolati (bordo rettangolo Dis. 2, braccia/mani: parte del 48,8% entro 2 px). Nessuna curva misurata sistematicamente entro 2 px sulle figure.
- Residui: tutti i punti 1–6. Verdetto: respinta, da ridisegnare (tamburo, due figure, capigliature, etichetta Dis. 3).

## image16 (2350x1824) — PARZIALMENTE CONFORME (non passa 1,5/2 px)
- Inchiostro soglia 110: A->B entro 2 px 80,2% / 4 px 90,2% / 8 px 95,6%; B->A 77,3% / 87,7% / 93,6%. Soglia 160: 76,7/85,7/93,3 e 82,7/90,5/95,0. Differenza media RGB 6,6. Il 20% circa dell'inchiostro è oltre 2 px: non entro tolleranza.
- Scarto colore medio per zona: ≤1,8 ovunque tranne centro (vestito) Δ 5,8: il tessuto è più ombreggiato/giallo-verdastro e con ombre laterali più scure dell'originale.
- Difetti:
  1. Capigliatura (x ~1000–1600, y 237–450 sul raster): trama e forma diverse (coda a spirale conica vs ciocche ondulate dell'originale), scarto >30 px sulla punta.
  2. Manica sinistra (x ~470–530, y 280–390; blob 897 px): polsino e pieghe diverse, bordo della manica più alto di circa 10–20 px.
  3. Vestito: pieghe interne (blob x 1050–1196, y 1277–1456; x 1262–1323; x 772–830, y 1335–1446) non coincidono; orlo inferiore e piedi spostati di alcuni px fino a ~15 px; sagoma laterale del vestito più larga a sinistra (stima 10–20 px).
  4. Riquadri: i due rettangoli e la linea punteggiata coincidono (la gran parte dell'inchiostro entro 2 px); l'originale ha anche il tratto superiore sporco/spezzato, qui assente (differenza voluta).
  5. «Dis. 4»: testo presente e identico; posizione spostata a destra di circa 10–15 px rispetto all'originale, peso del carattere simile.
- Entro tolleranza: rettangoli, cornice punteggiata, banda rossa, scarpe in gran parte (≈80% dell'inchiostro entro 2 px).
- Residui: punti 1–3 e 5.

## Conclusione
Né image15 né image16 rispettano rette ≤1,5 px / curve ≤2 px sull'intera figura. image16 è vicina (80% entro 2 px, 95,6% entro 8 px), image15 è lontana (49% entro 2 px). Il controllo è arrivato in fondo per entrambe; il verdetto è NON CONFORME per entrambe. Non verificati: confronto visivo a 4× ritaglio per ritaglio di tutte le sotto-zone (fatti ritagli affiancati in ctl/s15*.png, s16*.png e differenza diff15/16.png).
