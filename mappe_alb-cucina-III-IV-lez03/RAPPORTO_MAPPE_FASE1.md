# RAPPORTO MAPPE · FASE 1 · alb-cucina-III-IV-lez03 · «Pasticceria» (Cucina, lezione 3)
Quattro mappe ritrovate (PNG originali in `mappe/cucina/Lezione 03 - Mappa 1..4.png`, non toccati). Ridisegnate in vettoriale con `strumenti_mappe/mappa_bes.js` (1920×1080, Figtree/Bricolage, testo ≥ 34 px). `controllo.json` di tutte e 4: «OK senza problemi» (nessuna sovrapposizione, nessun riquadro fuori schermo, carattere minimo 34 px). Ogni cartella `mappa_N/` ha: `mappa.json` (con la frase di voce `voce` di ogni riquadro), `full.png`, `passo_NN.png` (ramo per ramo, riquadro giallo), `mappa_pagina.pdf`, `controllo.json`.

## Parole, struttura, frecce
- **Parole identiche: sì** per tutte e 4, controllate riga per riga sul PNG ingrandito 2× (nessuna parola in più, nessuna in meno). Le scritte dei riquadri titolo, in maiuscolo nell'originale, sono scritte in maiuscolo/minuscolo (richiesta §6).
- **Struttura e frecce:** stessi riquadri, stessi collegamenti. Cambia solo l'impaginazione (testo da 12 px a 34 px): in alcune mappe il titolo del ramo sta a sinistra del suo riquadro invece che sopra; le linee sono frecce ortogonali con punta (richiesta §6); dove il testo era lungo i riquadri hanno 2 colonne.
- **Refusi corretti: nessuno** trovato. Lasciati come nell'originale: «A -18 °C» (con trattino), «Pasticceria fresca:» seguita da «secchi/freschi/semifreddi/gelati» allo stesso livello, «Tarte Tatin».
- **Titoli scritti da noi (nessuna mappa ha una domanda):** 1 «Che cosa comprendono la pasticceria, i dolci e gli impasti base?»; 2 «Che cosa sono le creme, le meringhe e i dessert?»; 3 «Che cosa sono lo zucchero, il cioccolato, il gelato e le farine?»; 4 «Che cos'è il commercio equo e quali materie prime riguarda?». Fatti con le parole del riquadro centrale della prof. Il riquadro centrale resta con le sue parole.

## Colori BES (per significato; la legenda in alto a destra è sempre intera)
- **Pesca** (concetto centrale): il riquadro centrale di ogni mappa.
- **Paglierino** (parole chiave): i titoli dei rami; in mappa 1 anche i riquadri «Dolci» e in mappa 2 «Nascono da»; in mappa 4 «Principi del fair trade».
- **Menta** (esempi e opere): elenchi di prodotti ed esempi (mappa 1: classificazione, conservazione, impasti base; mappa 2: mignon, entremets, tipologia; mappa 3: cioccolato, marzapane, gelato, conserve; mappa 4: materie prime).
- **Celeste** (date, sequenze): valori, livelli e procedure: mappa 2 meringhe (temperature e modi di preparazione), mappa 3 farine (tipi, forza, lievitazione) e sciroppi/decorazioni (zucchero+acqua, controllo).
- **Lilla** (conseguenze): solo mappa 4, «Obiettivo». Scelta interpretativa: la master può cambiarla.
Abbinamento a mio giudizio e non dalle mappe originali (che avevano colori diversi): da ricontrollare.

## Mappa 3: caso particolare
Ha circa 60 righe di testo: a 34 px entra in una schermata solo con 4 colonne di riquadri (titolo del ramo sopra, scritte a capo, fino a 10 px dal bordo basso). Ho tenuto 34 px, come da regola. Le frecce dalla mappa centrale scendono in comune e due scendono da una linea laterale: è la struttura dell'originale.

## Collocazione (dettaglio in `piano_inserimento.json`)
| Mappa | Parte | Dopo / prima | Secondi nel video attuale |
|---|---|---|---|
| 1 Pasticceria, dolci e impasti base | 1 | dopo D4b, prima di P4 (argomento 4) | 2096,597 |
| 2 Creme, meringhe e dessert | 1 | dopo D5b, prima di P5 (argomento 5) | 3048,416 |
| 3 Zucchero, cioccolato, gelato e farine | 2 | dopo A9x3, prima di P9 (argomento 9) | 2131,475 |
| 4 Commercio equo e materie prime | 2 | dopo D10b, prima di P10 (argomento 10) | 2383,361 |
Il taglio è sempre alla fine di un pezzo della prof (confine tra D e P), mai dentro la sua voce. Nessuna mappa è nel punto di un'altra. **Spiegone di Parte 2:** serve; proposta (senza nuove voci) nel piano: le mappe 1 e 2 al posto dell'immagine dell'argomento 4 e 5. **Mappa finale della lezione:** la prof non ha fatto una mappa unica e §6 vieta di inventarla; proposta facoltativa «Le mappe della lezione» con le 4 mappe intere, voce `MAPPE_FINALE_RIEPILOGO` (circa 14 s). Decide la master.

## Voci (in `voci_mappe.json`, aggiunte a `testi_voci.json` sul ramo voci)
`MAPPA_1_PASTICCERIA_IMPASTI_BASE` (109 parole), `MAPPA_2_CREME_MERINGHE_DESSERT` (108), `MAPPA_3_ZUCCHERO_CIOCCOLATO_GELATO_FARINE` (144), `MAPPA_4_COMMERCIO_EQUO` (58), più la facoltativa `MAPPE_FINALE_RIEPILOGO`. Durata prevista 25–60 s circa. Ogni voce è la somma delle frasi `voce` dei riquadri nell'ordine di `ordine`: dopo la generazione basta trascrivere e allineare le frasi per avere il tempo di ogni riquadro. Numeri e simboli letti per esteso («a più tre gradi centigradi», «minore di centosettanta», «massimo trentacinque per cento»); nomi stranieri e francesi come scritti (soufflé, crêpes, crème brûlée, éclair, Saint Honoré, Tarte Tatin, fair trade: da controllare la pronuncia). Nessun nome della docente.

## Anomalie e dubbi per la master
1. **«TpT» (mappa 3, marzapane):** sigla non spiegata dalla prof nel materiale che ho; nella voce l'ho letta «T p T, cioè tant pour tant» (significato corrente in pasticceria, non scritto nella mappa). Se non va bene, togliere «cioè tant pour tant» (ma la regola BES vuole le sigle rispiegate).
2. **Forza W:** nella voce «forza doppia vu»; sullo schermo «W». «deboli (<170)» e «forti (>240)» come li ha scritti lei; il rapporto di consegna già segnalava «W <130-170» strano.
3. **Mappa 3 raggruppa argomenti lontani** (zuccheri nella Parte 1, il resto nella Parte 2): messa nell'ultimo (9, farine), nella Parte 2, come da regola.
4. **Mappa 2 (mignon, entremets)** è di argomento 1; messa all'argomento 5 per la regola «dopo l'ultimo argomento coperto».
5. Nella mappa 1 «Pasticceria fresca:» e i quattro elementi dopo sono allo stesso livello, come nell'originale (probabile refuso di livello, non toccato).
6. Le frecce dell'originale non avevano punta e alcune erano oblique: ora sono ortogonali con punta.

## NON verificato
- Ascolto delle voci (non ancora generate), tempi dei riquadri, e lunghezza reale.
- Inserimento nel video, dissolvenze, ricodifica, controllo rapido, PDF A4 delle mappe con copertina «MAPPE» (fase 2).
- I secondi del piano sono letti dalla `timeline_Parte*.json` del ramo revisione (pezzi e durate), non sul video.
- Il confronto con l'originale è fatto a vista su ingrandimenti, non con un programma.
- `mappa_pagina.pdf` è la pagina 1920×1080 della singola mappa (non l'A4 con copertina).
