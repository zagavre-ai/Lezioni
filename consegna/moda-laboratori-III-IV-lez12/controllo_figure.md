# Controllo figure «Cappotti» (Laboratori tecnologici ed esercitazioni)

Controllore separato (non ha disegnato le figure). Solo lettura su `/home/user/w/m/px/ppt/media`, `/home/user/w/b/fig`, `/home/user/w/b/i37.png`.

## Metodo (cosa è stato davvero misurato)

- Rasterizzazione dell'SVG a 4× (Chromium, viewBox reale) contro l'originale ingrandito 4× Lanczos, ritagliato alla stessa altezza del viewBox.
- **Scarto contorni**: contorno = bordo della maschera «non bianco» (min canale < 215, apertura 3×3) su entrambe le immagini; distance-transform simmetrica (originale→rifacimento e rifacimento→originale), valori in px dell'originale (÷4). Colonne: media, p95, p99, massimo, % punti oltre 1,5 px e oltre 2 px.
- Il massimo è spesso una macchiolina isolata: per il giudizio conta p99 e la % oltre 2 px. Il confronto distingue la posizione dei bordi: **non misura lo spessore del tratto** (che è un difetto a parte, vedi note).
- Misure aggiuntive: rapporto inchiostro (spessore tratto), conteggio pixel per colore (rosso, verde, arancio, blu di riempimento), sovrapposizione del testo bianco su azzurro.
- Un primo metodo (scheletro delle linee) è stato abbandonato perché troppo lento e non attendibile sui riempimenti: non uso i suoi numeri (tranne il rapporto d'inchiostro dei disegni al tratto, 4/16/17/37).
- **Controllo a vista** (affiancato originale/rifacimento a 4×, mezza risoluzione): 8, 12, 13, 16, 17, 18, 21, 22, 23, 32, 34, 37, 40, 41, 42 (15 figure, incluse sagome 8,18,22,40,41 e tracciati 12,13,21,23,34). Le altre figure: **«non verificate a vista»**: le scritte lì NON sono controllate parola per parola.
- **Limite generale**: in tutti gli SVG non c'è alcun elemento `<text>`: le scritte sono contorni tracciati (potrace). Quindi sono «identiche» solo nel senso di forma tracciata; nelle figure viste il tracciato ingrossa/sfrangia le lettere e distrugge i caratteri piccoli bianchi su azzurro.
- Non ho misurato la tolleranza «rette 1,5 px / curve 2 px» separatamente per rette e curve (non ho estratto le primitive): il criterio applicato è su tutto il contorno (p99 e % oltre 1,5 / 2 px).

## Tabella per figura

| Fig | Scarto medio px | p95 | p99 | max | % >1,5 px | % >2 px | A vista | Scritte presenti/identiche | Difetti trovati |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0.21 | 0.5 | 1.12 | 2.75 | 0.2 | 0.1 | no | non verificate a vista; lettere tracciato (punti/lettere) non confrontate | tratto 1,22x più inchiostro dell'originale (linee più spesse); grigi scuri originali (8-60) resi 63-110 |
| 6 | 0.12 | 0.25 | 0.5 | 3.25 | 0.1 | 0.1 | no | solo numerico: testo bianco su azzurro sovrapposto 0,86 | linee rosse tratteggiate rese grigio-bruno; scritte non verificate a vista |
| 7 | 0.2 | 0.5 | 0.75 | 4.85 | 0.1 | 0.0 | no | solo numerico: testo bianco sovrapposto 0,93 | come 6 (rosso perso); scritte non verificate a vista |
| 8 | 0.13 | 0.25 | 0.5 | 4.47 | 0.3 | 0.2 | sì | PARZIALI: presenti ma illeggibili/alterate | testo bianco su azzurro (CP1, «v.v. +6°», Dietro, Paramontura, DF) reso come contorni sfrangiati: «v.v.» diventa «ψψ»; tratteggi rossi resi grigio-bruno; didascalie ingrossate/doppio bordo |
| 9 | 0.15 | 0.56 | 1.0 | 13.48 | 0.3 | 0.2 | no | solo numerico: testo bianco sovrapposto 0,95 (px testo +47%) | rosso tratteggiato perso (323→0 px rossi); macchie isolate max 13 px; scritte non verificate a vista |
| 10 | 0.1 | 0.25 | 0.5 | 5.06 | 0.1 | 0.1 | no | solo numerico: 0,92 | rosso non reso come in originale; scritte non verificate a vista |
| 11 | 0.23 | 0.5 | 1.0 | 3.34 | 0.3 | 0.2 | no | non verificate | pixel grigi di fondo riempiti diversamente (grigio 188 = 69% nell'originale, 81% nel rifacimento); non verificata la figura |
| 12 | 1.05 | 4.25 | 15.75 | 50.75 | 15.8 | 15.6 | sì | presenti; titolo identico | TAGLIATA in altezza (viewBox 400 su 624): sotto c'è un blocco di testo (elenco «Si ricopia sia la parte destra…», 11 righe) non presente nell'SVG; profili con sbavature/macchioline lungo i bordi interni (r→o medio 1,6 px, 15,8% oltre 2 px) |
| 13 | 0.19 | 0.75 | 1.06 | 3.51 | 0.3 | 0.0 | sì | presenti; scritte «Rappresentazione dei volumi», «Valore della vestibilità…» sì, con tratto ingrossato | figurino rosso reso arancione (colore alterato); contorno corpo/gambe nero reso a doppio contorno; DAVANTI/DIETRO in grassetto |
| 15 | 0.13 | 0.25 | 0.5 | 11.18 | 0.3 | 0.3 | no | solo numerico: 0,86 | rosso perso; scritte non verificate a vista |
| 16 | 0.34 | 0.5 | 0.79 | 1.95 | 0.0 | 0.0 | sì | presenti, identiche (didascalia «Mappa intera del davanti del cappotto a doppio petto») ma in grassetto con alone | tratto 2x più spesso (ink ratio 1,99): linee sottili da 1 px rese ~2 px; centro linea entro 0,3 px |
| 17 | 0.28 | 0.5 | 0.75 | 2.0 | 0.0 | 0.0 | sì | presenti (E1–E5, A1, A2, F1–F4, B1, B2, C1–C3, D…, H, H1) identiche; didascalie in grassetto | tratto 1,8x più spesso; tratteggio VERDE reso grigio; punti blu delle lettere mantenuti |
| 18 | 0.3 | 0.75 | 5.59 | 14.01 | 2.9 | 2.7 | sì | presenti (CP1a, v.v. +6°, Davanti, DF, Fianchetto, Paramont. davanti, Interno tasca) leggibili ma più sbiadite/ingrossate | azzurro di fondo lievemente diverso (19,180,228 vs 10,185,237); bordi: 2,9% oltre 2 px (max 14 px, sbavature sul bordo sinistro dell'ultimo pezzo) |
| 19 | 0.12 | 0.35 | 0.75 | 1.12 | 0.0 | 0.0 | no | non verificate a vista | rosa ok (235,109,164); rosso/tratteggi non verificati; nessun difetto numerico sul contorno |
| 20 | 0.28 | 0.5 | 0.56 | 1.52 | 0.0 | 0.0 | no | non verificate | nessun difetto numerico sul contorno |
| 21 | 0.4 | 0.9 | 1.35 | 7.25 | 0.8 | 0.5 | sì | PLAT/DAVANTI/DIETRO presenti; «PLAT» da arancione a NERO, DAVANTI/DIETRO in grassetto nero (originale grigio) | linee rese come DOPPIO contorno (due tracciati paralleli per ogni linea invece di una) su tutto il plat; anatomia dei bottoni ok |
| 22 | 0.21 | 0.5 | 0.5 | 17.5 | 0.1 | 0.1 | sì | titolo presente; nessuna altra scritta | COLORE SBAGLIATO: azzurro chiaro (159,217,246) → azzurro saturo (1,157,226); rosa (244,180,209) → malva scuro (195,108,142); contorni originali scuri sui pezzi persi/sovrapposti; scritta pixel bianchi +220% (1073→3441); tagliata (505 su 721) con elenco puntato sotto non presente |
| 23 | 0.48 | 0.75 | 11.23 | 49.51 | 2.3 | 2.2 | sì | presenti: titolo e numeri 1-6 | numeri 1-6 da ROSSO ad ARANCIONE; tratteggio rosso reso bruno; bordo nero del pezzo 3 reso grigio; tagliata (525 su 673) con elenco sotto non presente; 2,3% contorno oltre 2 px (max 49 px: tracce del taglio) |
| 24 | 0.14 | 0.5 | 0.5 | 5.15 | 0.1 | 0.1 | no | non verificate | tagliata (565 su 711): sotto, testo non presente; verde 11149→8915 px (-20%); linee nere interne rese grigio scuro |
| 25 | 0.29 | 0.75 | 1.12 | 5.26 | 0.4 | 0.2 | no | non verificate a vista | grigi scuri originali (8-33) resi 82-107; rosso 2488→1903 |
| 27 | 0.13 | 0.25 | 0.5 | 6.05 | 0.2 | 0.1 | no | solo numerico: 0,87 | rosso perso (277→1); scritte non verificate a vista |
| 28 | 0.3 | 0.5 | 0.75 | 4.26 | 0.3 | 0.2 | no | solo numerico: 0,95 | AZZURRO di fondo alterato: (10,185,237) → (86,208,243) più chiaro; rosso non fedele |
| 29 | 0.29 | 0.5 | 0.75 | 3.29 | 0.1 | 0.0 | no | solo numerico: 0,86 | rosso perso (64→0) |
| 30 | 0.12 | 0.25 | 0.56 | 5.52 | 0.2 | 0.2 | no | solo numerico: testo bianco 191→75 px, sovrapposizione 0,76 (scritte parziali!) | azzurro alterato (10,185,237)→(57,196,241); testo bianco ridotto a meno della metà |
| 31 | 0.25 | 0.5 | 0.56 | 6.73 | 0.4 | 0.3 | no | solo numerico: 0,90 | rosso perso (164→0) |
| 32 | 1.34 | 5.83 | 14.47 | 33.27 | 18.1 | 18.0 | sì | titolo ok; nessun'altra scritta | TAGLIATA (445 su 532), elenco sotto non presente; margine di cucitura azzurro scuro tratteggiato/frastagliato lungo tutti i bordi interni; rosso perso (720→2) |
| 33 | 0.55 | 1.75 | 8.0 | 59.47 | 5.4 | 4.7 | no | solo numerico: 0,97 | tagliata (445 su 522), testo sotto non presente; r→o 0,94 px medio, max 59 px; 4,7% oltre 2 px |
| 34 | 0.55 | 1.82 | 7.21 | 8.55 | 5.7 | 4.9 | sì | titolo ok | tagliata (205 su 269); contorno azzurro scuro più frastagliato; 4,9% contorno oltre 2 px; arancio spurio (1% px) attorno al titolo/bordi |
| 35 | 0.25 | 0.75 | 1.25 | 15.75 | 0.6 | 0.3 | no | non verificate | grigi scuri resi più chiari (7→62-83) |
| 37 | 0.33 | 0.56 | 0.75 | 83.82 | 0.1 | 0.0 | sì | PARZIALI: didascalia «Mappa della mantella con dietro e davanti uniti sulla linea delle spalle» presente ma illeggibile/storpiata («linea delle spalle» → «linen dolle spalle») | tratto 2x più spesso; TRATTEGGIO ROSSO reso grigio; contorni entro 0,3 px |
| 38 | 0.16 | 0.56 | 1.0 | 2.7 | 0.0 | 0.0 | no | solo numerico: 0,85 | rosso perso (39→0) |
| 39 | 0.14 | 0.5 | 1.0 | 3.5 | 0.2 | 0.1 | no | solo numerico: 0,80 | rosso perso (42→0) |
| 40 | 0.16 | 0.5 | 0.79 | 8.05 | 0.1 | 0.1 | sì | PARZIALI: «CP3», «Colletto», «DF» quasi invisibili (bianco su azzurro, tratto ridotto: px bianchi 256→152); etichette tracciato (D, D1…, A, A1, A2, B1, C, C1) presenti, identiche, in grassetto | azzurro alterato (32,197,244 vs 10,185,237); lettere blu/grigio mantenute |
| 41 | 0.41 | 0.5 | 0.75 | 63.35 | 0.6 | 0.3 | sì | PARZIALI: «CP3», «Sottocolletto», «Sopracolletto», «DF» presenti ma sfocate/illeggibili; didascalie ok ma grassetto con alone | tratteggio rosso reso azzurro-grigio; 0,6% contorno oltre 1,5 px; max 63 px (macchia isolata) |
| 42 | 0.16 | 0.25 | 1.0 | 7.85 | 0.7 | 0.6 | sì | presenti: PLAT, DAVANTI, DIETRO, titolo | TAGLIATA A META' FIGURA: viewBox 405 su 511: il DIETRO del plat (camicia) è troncato in basso (nell'originale prosegue sotto y=405); elenco puntato sotto non presente; rosso perso (593→16); linee seam azzurre scure parzialmente perse |
| 43 | 0.65 | 6.96 | 8.22 | 40.0 | 8.0 | 6.7 | no | non verificate a vista | tagliata (205 su 278), testo sotto non presente; r→o 1,07 px, 6,7% oltre 2 px; rosso perso (760→39), arancio spurio |

Figure 5, 14, 26, 36 escluse (foto/figurini raster). Fig. 37: confronto con `/home/user/w/b/i37.png`.

## Esito contorni (solo posizione dei bordi)

- Entro soglia (p99 ≤ 2 px e < 1% oltre 2 px): 4, 6, 7, 8, 9, 10, 11, 13, 15, 16, 17, 19, 20, 21, 22, 24, 25, 27–31, 35, 37–42 (macchie isolate fino a 13 px in 9, 15, 35, 41, 37 sono residui da pulire).
- **Fuori soglia**: 12 (15,6% >2 px), 32 (18%), 33 (4,7%), 34 (4,9%), 43 (6,7%), 23 (2,2%), 18 (2,7%). Sono bordi in più/sbavature del rifacimento (rifacimento→originale), non bordi spostati (originale→rifacimento medio 0,1–0,25 px).

## Difetti trasversali (vale per quasi tutte le figure)

1. **Scritte**: sempre tracciate, mai testo vettoriale; ingrossate e con alone. Bianco su azzurro (CP1, CP3, v.v. +6°, DF, Dietro, Paramontura, Colletto, Sottocolletto…) degradato fino all'illeggibile in 8, 40, 41, 37 (testo grigio), 30 (px bianchi −60%). Non rispetta «scritte identiche».
2. **Colore**: linee tratteggiate ROSSE originali rese grigio/bruno nella maggior parte delle figure (rosso → 0 px in 8, 9, 12, 15, 21, 27, 29, 31, 38, 39, 32; <10% in 42, 43); tratteggio VERDE reso grigio in 17; arancio/rosso di figurino e numeri → arancione in 13 e 23; **riempimenti alterati**: 22 (azzurro e rosa molto più scuri/saturi), 28, 30, 40 (azzurro più chiaro), 18 (leggermente più scuro). Linee nere originali (8–36) rese grigie (63–110) in 4, 13, 25, 35.
3. **Spessore tratto**: linee sottili di 1 px rese 1,8–2× più spesse in 16, 17, 37 (rapporto inchiostro 1,99/1,81/1,99), 1,22× in 4; contorni dei plat (13, 21, 42) tracciati come doppio profilo.
4. **Taglio in altezza**: 12, 22, 23, 24, 32, 33, 34, 42, 43 tagliate via viewBox. Il testo sotto (elenchi «Si ricopia…», «Si aggiunge 1 cm di cucitura…») NON è nell'SVG (da verificare che sia riportato come testo nella slide: non verificato). **In 42 il taglio passa dentro il disegno del DIETRO del plat**: figura troncata.

## Riepilogo

- **Difetti trovati**: 7 figure con contorni fuori soglia; scritte degradate (sistematico, 4 figure illeggibili a vista); colore alterato in ~25 figure (rosso/verde persi, 22/28/30/40 riempimenti); spessore tratto 3 figure; 1 figura troncata (42); 9 figure tagliate con testo sotto non incluso.
- **Già corretti**: non verificabile da me (il file `chk_fig.json` contiene solo la % di pixel con diff > 80 e non segnala colori né scritte; non conosco correzioni successive). Per quanto ho visto negli SVG correnti: nessuno dei difetti sopra è risolto.
- **Residui**: tutti i difetti elencati, tranne dove la tabella indica «solo numerico» senza difetto di contorno (sono comunque non verificati a vista per le scritte).
- **Giudizio**: i cartamodelli NON superano il controllo «scritte identiche» e «colori/tratto fedeli»; i contorni sono invece entro tolleranza nella maggior parte delle figure (da ripulire 12, 18, 23, 32, 33, 34, 43).
- Non verificato: tolleranza separata rette/curve; scritte delle 21 figure non viste a vista; presenza del testo tagliato nella slide/dispensa.