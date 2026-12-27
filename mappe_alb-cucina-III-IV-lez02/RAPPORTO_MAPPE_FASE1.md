# Mappe 27/12 · Cucina lez02 «Prodotti ittici» (alb-cucina-III-IV-lez02) · FASE 1

Cartella: `mappe_alb-cucina-III-IV-lez02/` (ramo `mappe-alb-cucina-III-IV-lez02`). Per ogni mappa: `mappa_N/` con `mappa.json` (box, ordine, frase della voce di ogni box), `spec.json` (impaginazione), `full.png`, `passo_NN.png`, `mappa_pagina.pdf`, `controllo.json`. Il tool `strumenti_mappe/mappa_bes.js` dà «OK senza problemi» su tutte e 4 (nessuna sovrapposizione, nessun fuori schermo, nessuna freccia che attraversa un riquadro, carattere minimo 34 px). I PNG originali non sono stati toccati.

## Strumento
Il tool non era nel mio worktree: l'ho preso da `/home/user/Lezioni/strumenti_mappe/` e l'ho esteso (compatibile con l'uso di prima): `colonne` (card su più colonne, mai spezzate dentro un gruppo), `via_x` / `via_y` (gomito della freccia), `"compatto": true`, controllo delle frecce che attraversano i riquadri. Nuovo `impila.py` (calcola le y dopo aver misurato le altezze). Il PDF è sempre 1920×1080 (una pagina): la copertina «MAPPE» e il formato A4 orizzontale restano per la fase di riconsegna.

## Parole identiche: sì
Ogni parola di ogni originale è presente e nessuna è stata aggiunta (confronto riga per riga a vista sui 4 PNG e sui full.png). Stessi riquadri, stessa gerarchia.
- Mappa 1: concetto centrale, Definizione, Macro categorie, Classificazione dei pesci, Molluschi e crostacei, con i loro riquadri.
- Mappa 2: centrale, Valutazione della freschezza, Acquacoltura (itticoltura), Sostenibilità ed etica, Canali di vendita.
- Mappa 3: centrale, Anisakis, Conservazione, Lavorazioni preliminari, Sfilettatura e tagli, Pulizia.
- Mappa 4: centrale, Cotture a calore secco e rapide, Cotture in umido o liquido, Cotture in forno, CBT.

## Titoli scritti da noi (gli originali non hanno la domanda)
1. «Come si classificano i prodotti ittici e quali sono le loro caratteristiche?» (dal titolo centrale)
2. «Come si valutano qualità, acquacoltura e sostenibilità?»
3. «Come si garantiscono la sicurezza alimentare e la preparazione?»
4. «Quali sono le tecniche di cottura dei prodotti ittici?»
Il titolo centrale resta come nell'originale, ma in maiuscolo/minuscolo (gli originali erano tutto maiuscolo).

## Refusi e ritocchi tipografici
Nessun refuso di ortografia trovato. Ritocchi: maiuscolo → maiuscolo/minuscolo; «-20 °C» e «-18 °C» con il segno meno vero («−»); apostrofo «Sott’olio» tipografico; «Refrigerazione→0 °C» con spazi attorno alla freccia. «Brachiuri», «Stomatopodi», «Anisakis», «sbarbatura» lasciati come nell'originale (forme corrette).

## Differenze di struttura (dichiarate)
- Impaginazione ridisegnata: testo a 34 px, card su 2 colonne dove serve, titolo in alto a sinistra, legenda in alto a destra. Le frecce non hanno punta nell'originale e partono a volte dalla card invece che dal titolo: qui tutte le ramificazioni vanno dal centro al titolo del ramo e dal titolo alla sua card (mappa 3: il ramo «Sfilettatura e tagli» nell'originale collegava la card al centro e il titolo alla card; ho usato la regola degli altri rami). Stessa cosa per i rami con collegamento obliquo (Molluschi e crostacei, Canali di vendita, Pulizia, CBT).
- Nelle card gli intestatari («Pesci», «Per habitat», «Aspetto», …) sono in blu Telesio senza pallino; le voci con pallino.

## Abbinamento colori BES (per significato)
- Pesca (concetto centrale): il riquadro centrale di ogni mappa.
- Paglierino (parole chiave): tutti i titoli di ramo; card «Definizione», «Macro categorie» (mappa 1) e «Sostenibilità ed etica» (mappa 2).
- Menta (esempi): Classificazione dei pesci (anguilla, salmone, storione…), Molluschi e crostacei (cozze, polpo, gamberi…), Acquacoltura (tipologie e ambienti), Canali di vendita, Conservazione, Sfilettatura e tagli (trancio, baffa…), le tre card delle cotture.
- Celeste (sequenze): segni di freschezza in ordine di controllo (mappa 2), Lavorazioni preliminari e Pulizia (passi in sequenza, mappa 3).
- Lilla (conseguenze): Anisakis (rischio e prevenzione, mappa 3), vantaggi della CBT (mappa 4).
La scelta è mia e interpretativa: la master può cambiarla cambiando `col` nel `mappa.json`.

## Voci Kore (testi su `voci-alb-cucina-III-IV-lez02`, `scambio/…/testi_voci.json`, 5 voci aggiunte, nessuna cancellata)
- `MAPPA_1_CLASSIFICAZIONE_PRODOTTI_ITTICI` (125 parole, circa 50 s)
- `MAPPA_2_QUALITA_ACQUACOLTURA_SOSTENIBILITA` (95 parole, circa 38 s)
- `MAPPA_3_SICUREZZA_PREPARAZIONE` (99 parole, circa 40 s)
- `MAPPA_4_COTTURE_PRODOTTI_ITTICI` (65 parole, circa 26 s)
- `MAPPA_5_FINALE_RIEPILOGO_OPZIONALE` (solo i quattro titoli centrali, circa 15 s): serve solo se la master vuole la mappa finale (vedi sotto); può non essere generata.
Solo parole delle mappe (le parentesi diventano «cioè …»; «<3%» → «meno del tre per cento», «3-10%» → «dal tre al dieci per cento», «<85 °C» → «meno di ottantacinque gradi»; numeri in lettere). Mai il nome della docente. Nel `mappa.json` ogni box ha la sua frase `voce` e `ordine`, nell'ordine di lettura: i tempi per box si ricavano trascrivendo la voce della master.
Sigle: GDO e CBT sono spiegate a voce («cioè grande distribuzione organizzata», «cioè cottura a bassa temperatura»); FAO detta come «FAO» come nel materiale, senza estensione (l'estensione non è nel PDF).

## Collocazione (`piano_inserimento.json`)
| Mappa | Parte | Dopo | Taglio nel video attuale | Argomento |
|---|---|---|---|---|
| 1 | 1 | AP1 | 462,218 s (inizio PIL1) | 1 classificazione |
| 2 | 2 | AP5 | 602,751 s (inizio PIL5) | 4–5, ultimo 5 |
| 3 | 2 | AP8 | 2035,518 s (inizio PIL8) | 6–8, ultimo 8 |
| 4 | 2 | AP9 | 2422,818 s (inizio PIL9) | 9 cotture |
Il confine è già un incrocio con dissolvenza da 0,5 s tra due pezzi Kore: mai dentro la voce della docente. Mappa finale: proposta opzionale in `piano_inserimento.json` (prima di VERIF, le 4 mappe intere 4 s ciascuna con la voce 5). Spiegone della Parte 2: mostrare la mappa 1 intera, ferma, nella frase del ripasso sulla classificazione (da decidere; servono i tempi di P2_SPIEGONE).

## Anomalie
- «ottenimento di 4 filetti» (pesci piatti, mappa 3): in lezione la docente dice «4-8 filetti» (già nel RAPPORTO_REVISIONE): lasciato come nella mappa.
- «zona FAO di pesca (es. Area 37 Mediterraneo)»: letto come «Area trentasette Mediterraneo».
- Mappa 1: «pesci azzurri (ricchi di omega-3)» è nel PDF/lezione; nessuna incongruenza trovata.
- Sigle GDO e FAO restano sullo schermo identiche all'originale (senza estensione): la regola BES chiede di rispiegarle anche sullo schermo. Se la master vuole, basta cambiare il testo delle card «supermercati (GDO)» e «zona FAO…». Da decidere.

## Non verificato
- Nessuna voce ascoltata (non generate): tempi per box da allineare dopo.
- Confronto con gli originali fatto a vista (immagini), non con riconoscimento del testo; i PNG originali sono piccoli (12 px) e ho letto ogni scritta a schermo intero.
- PDF: una pagina 1920×1080 per mappa, non A4, senza copertina «MAPPE».
- Nessun montaggio, nessuna codifica, nessun controllo rapido (fasi successive).
- Il tempo di lettura delle voci (secondi) è una stima a 2,5 parole al secondo.
