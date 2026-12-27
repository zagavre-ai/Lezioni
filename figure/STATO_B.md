# Supporto B · Laboratori 12 · stato (27/12/2026)

Figure assegnate: 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28.

## Fatte e pubblicate (SVG + controllo misurato)
17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28.

## Controllo separato (3 agenti, 27/12) e correzioni
- Corretti: 19 e 20 (linee grigie interne del drittofilo aggiunte, trattini rossi più fini); 17 (etichetta E blu); 22 (anelli più sottili, colori dei contorni); 23 (buchi nei bordi, numeri 5-6); 24 (apostrofo dritto, colore contorno); 27 (linguetta DF sulla paramontura).
- Misure finali (p99 px, originale→disegno / disegno→originale): 17 1,41/0,71; 18 0,50/0,56; 19 0,79/0,56; 20 0,75/0,56; 21 1,0/7,3; 22 2,0/3,25; 23 2,25/0,75; 24 1,25/1,25; 25 1,25/2,0; 27 0,56/0,5; 28 0,56/0,5.
- **Difetti residui (non corretti):** 21 bottoni come macchie piene e DAVANTI/DIETRO più grandi; 22 qualche trattino grigio spurio, orlo spesso (8,9% punti >2 px); 25 figurino a tratti spezzati e linea centrale della quadrettatura; 28 piccoli segni grigi alla punta della pince; 17 linea F1 tratteggiata invece che piena. Un secondo controllo separato dopo queste ultime correzioni NON è stato fatto.

## Secondo giro (27/12, richiesta della master)
- Fatti: 21 bottoni ad anello con punto (cerchi veri) e DAVANTI/DIETRO alla misura dell'originale; 25 stesso per i bottoni del collo, quadrettatura rifatta come rette vere continue; 22 contorni più sottili; 17, 19, 20 tratteggi rossi uniti in catene con vero tratteggio regolare (strumento `strumenti/regdash.py`); 28 segni spuri alla punta della pince tolti. Elenchi piccoli lasciati come sono (decisione della master).
- Controllo separato n. 2 (agente, solo confronto a vista di pannelli affiancati ridotti, non ritagli zoomati): 28 conforme; 19 e 20 conformi con riserve basse; 17 parzialmente; 21, 22, 25 NON conformi.
- **Difetti residui dichiarati:** 21 contorno esterno ancora più spesso dell'originale (circa 1,5×), bottoni un po' grandi, qualche puntino spurio sui fianchi; 25 verticale centrale e gambe più nere dell'originale, rosso del figurino sporco, bottoni del collo più deboli; 22 giudizio contrastante: il controllo 1 diceva contorni troppo spessi, il 2 troppo sottili (misure: 8% dei punti oltre 2 px), cuneo scuro con punta diversa, puntini spuri sul secondo pezzo blu e rosa in basso; 17 linea F1 ancora tratteggiata, qualche punta di freccia lungo i tratteggi; 19/20 tratteggi con grumi residui. Il carattere è sempre Figtree (sans), l'originale è serif a lastra.
- Non fatto: un terzo controllo dopo queste ultime osservazioni.

## Da sapere (limiti dichiarati)
- Gli originali sono raster piccoli (fig. 21: 144×619 px): il vettoriale segue i pixel disponibili, con tolleranze misurate in `figN_controllo.md`.
- Figure 22, 23, 24: gli elenchi puntati sotto le figure sono dentro l'SVG come testo. Il corpo del testo è identico all'originale (circa 11–12 px nel viewBox): a figura mostrata a tutta altezza (1080 px) resta sotto i 22 px richiesti; per questi elenchi la chat di montaggio può mostrarli come righe di testo a parte.
- Nelle figure 21 e 25 le etichette DAVANTI/DIETRO sono state ingrandite a 12 px per la leggibilità (l'originale ha circa 8 px).
- Il carattere è Figtree (incorporato nell'SVG, sottoinsieme); l'originale è un serif a lastra.
- Strumenti usati per il disegno: `figure/strumenti/` (vec.py, cmp.py, render.js, cfgN.py).
