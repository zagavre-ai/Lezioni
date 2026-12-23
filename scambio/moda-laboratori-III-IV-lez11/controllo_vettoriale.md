# Controllo vettoriale 5 figure (controllore indipendente)
Metodo: dfill/dline rasterizzati a 4x (flatten Bezier, even-odd), confronto con originale Lanczos 4x. Soglie: rette 1,5 px, curve 2 px.
## Sagoma di riempimento (maschera satura dell'originale, pezzi area>=900) – pezzi (indice): IoU / dist. max / media (px a 4x)
- base: 0 .996/2.0/0.59; 2 .988/2.0/0.74; 4 .989/2.0/0.59; 5 .996/2.0/0.58; 9 .996/2.0/0.65; 10 .995/2.0/0.58
- guru: 0 .995/2.0; 2 .991/2.2; 4 .981/2.0; 6 .991/2.0; 9 .994/2.0; 11 .992/2.0; 13 .991/2.0; 14 .994/2.0
- classica: 1 .997/2.0; 2 .948/2.0; 7 .997/2.0; 23 .987/2.0
- chanel: 1 .995/2.0; 5 .988/2.0; 6 .993/2.0; 8 .995/3.0; 9 .994/2.0; 11 .993/2.0; 12 .992/2.0; 15 .988/2.2
- organza: 0 .996/3.0; 3 .996/2.2; 4 .945/2.0; 5 .993/2.0; 9 .994/2.0; 14 .995/2.0; 16 .994/2.0
Oltre soglia 2 px (curve): guru p2 (+0,2), guru p4..; chanel p8 (+1,0 → 3,0), chanel p15 (+0,2), organza p0 (+1,0 → 3,0), organza p3 (+0,2). Nessuna oltre 3 px. Medie 0,55–0,74 px. Nota: la misura 2,0 è quantizzata (p99 = 2,0): lo scarto è al limite in quasi tutti i pezzi (margine nullo). Pezzi piccoli (classica 2 area 941 e organza 4 area 1067, IoU .945–.948, sono la paramontura minuscola/tassello).
## Sagoma completa incluso contorno scuro/colorato (non vuoto)
Rispetto alla sagoma "tutto l'inchiostro" lo scarto del riempimento è 5–19 px (4x) in molti pezzi (base fino a 39 px su p0 per aggancio ai pezzi adiacenti/scritte, guru p14 19, chanel p11 17, organza p5 16, organza p3 14): il vettoriale usa solo la maschera satura e il contorno colorato originale non è ricostruito.
## Difetti di fedeltà (visivi)
1. Colore contorni: originale = contorno azzurro/rosa (#1E9BD7 / rosa) con filo scuro sottile; vettoriale = contorno blu notte spesso (≈8 px a 4x) su tutti i pezzi. Tutte e 5 le figure.
2. Orli (fascia piena azzurra #00A0E0 in base, guru, classica-dietro): nel vettoriale diventano fasce blu notte. base 6 fasce; guru 6; classica 1.
3. Contorni parziali: nel vettoriale il tracciato scuro copre solo parte del bordo (copertura pixel scuri ±2px: base 95%, guru 91%, organza 65%, chanel 54%, classica 45%). organza: manca il contorno su lato sinistro/ basso di DAVANTI e PARAMONTURA DAVANTI, sul bordo inferiore interno di PARAMONTURA DIETRO; classica: contorno rosa della FODERA sostituito da scuro.
4. Tracce spurie: parole tronche in alto nel vettoriale: classica "INDUSTRIALIZZA", organza "INDUSTRIALIZZATE" (residui del titolo, incompleti).
## Scritte/segni
Originale: titolo arancione per figura; nomi pezzi in grigio maiuscolo.
- base: titolo "SAGOME INDUSTRIALIZZATE DELLA GIACCA BASE" MANCA; nessun nome pezzo nell'originale.
- guru: titolo MANCA; nomi MANCANO: DAVANTI, PARAMONTURA DAVANTI, PATTINA, FIANCHETTO, DIETRO, SOPRAMANICA, SOTTOMANICA, PARAMONTURA DIETRO.
- classica: titolo "SAGOME INDUSTRIALIZZATE DEL DIETRO DELLA GIACCA CLASSICA" MANCA (c'è solo "INDUSTRIALIZZA" spurio); nomi MANCANTI: DIETRO, PARAMONTURA DIETRO, FODERA DIETRO.
- chanel: titolo MANCA; nomi MANCANTI: DIETRO, PARAMONTURA DIETRO, FODERA DIETRO, DAVANTI, PARAMONTURA DAVANTI, FODERA DAVANTI, SOPRAMANICA, SOTTOMANICA.
- organza: titolo MANCA (solo "INDUSTRIALIZZATE" spurio); nomi MANCANTI: PARAMONTURA DIETRO, PARAMONTURA DAVANTI, DIETRO, DAVANTI, SOPRAMANICA, SOTTOMANICA.
- Presenti: diritto filo (linee verticali), punti/fori ripresa, tacche principali, segno "J" nelle paramonture/pattina. Tacche minute sul bordo: parzialmente perse dove il contorno è partial (non contate singolarmente).
- Testo "Si ricopiano..." (elenco puntato) fuori pezzi: non presente (verosimilmente voluto, da confermare).
## Giudizio: NON CONFORME
Geometria dei riempimenti entro ~2–3 px (4 pezzi a 3,0 e 5 a 2,2 oltre soglia 2 px, margine nullo sulle altre), ma contorni/colori orli diversi dall'originale, contorni incompleti e tutte le scritte (titoli e nomi dei pezzi) assenti, con 2 titoli tronchi spuri.
