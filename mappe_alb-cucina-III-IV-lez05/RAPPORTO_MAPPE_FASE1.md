# RAPPORTO MAPPE · FASE 1 · alb-cucina-III-IV-lez05 (Made in Italy)

Materia: Laboratorio enogastronomico cucina. 5 mappe (originali PNG non toccati, estratti con `git show`).
Strumento: `strumenti_mappe/mappa_bes.js` (+ piccole aggiunte: freccia da su a giù con linea comune `bus`, riga semplice senza pallino `l=-2`). Il generatore dei JSON è `strumenti_mappe/gen_lez05.py`.
Uscite per ogni mappa in `mappaN/`: full.png, passo_NN.png (ramo per ramo, riquadro giallo), mappa.html/svg, mappa_pagina.pdf, controllo.json. Tutte e 5: «OK senza problemi», carattere minimo 34 px, nessuna sovrapposizione, nessun fuori schermo.

## Parole identiche
Sì, controllate a occhio, riga per riga, sull'originale (anche con ingrandimenti 2× delle caselle piccole): ogni parola dell'originale è presente, nessuna in più. **Non ho fatto un confronto automatico (OCR).**
- Refusi corretti: **nessuno trovato** nelle 5 mappe. «Pecora alla cottora» è un piatto abruzzese vero: lasciato com'è. Maiuscole dei titoli: l'originale è tutto maiuscolo (carattere della prof), il vettoriale è maiuscolo/minuscolo (§6).
- Frecce «→» nei Fattori della varietà (mappa 1): mantenute.

## Cosa ho cambiato di struttura (da dichiarare)
- **Titolo del riquadro regione e suo elenco sono ora UN solo riquadro** (nell'originale sono due riquadri uniti da una linea): a 34 px i due riquadri non entrano in 1920×1080. Le linee tra titolo e elenco spariscono; restano le linee dal centro ai rami. Stesse parole, stessa gerarchia centro → regioni.
- La mappa 1 ha lo stesso schema (centro, 2 sopra, 3 sotto); la mappa 2 e la 4 hanno 2 regioni sopra e 3 sotto; la mappa 3 ha solo 3 sotto (come l'originale); la mappa 5 ha 3 sopra e 3 sotto.
- Le frecce hanno la punta (nell'originale sono linee senza punta) e partono dal centro verso i rami.
- Il riquadro «Fenomeno che imita…» e «Identità gastronomica…» sono testo senza pallino, come l'originale.

## Titoli scritti da noi (nessuna mappa aveva la domanda)
1. «Che cosa sono il Made in Italy, la valorizzazione e le certificazioni?» (parole del centro della mappa)
2. «Quali sono i prodotti e i piatti del Nord Italia occidentale?»
3. «Quali sono i prodotti e i piatti del Nord Italia orientale?»
4. «Quali sono i prodotti e i piatti del Centro Italia?»
5. «Quali sono i prodotti e i piatti del Sud Italia e delle isole?»
Il centro di ogni mappa resta come nell'originale. Se la master preferisce altre domande, basta cambiare `titolo_mappa` e rilanciare lo strumento.

## Colori BES (per significato; legenda in alto a destra)
- Centro di ogni mappa: **pesca** (concetto centrale).
- Mappa 1: Italian sounding, Certificazioni UE, Made in Italy → **paglierino** (parole chiave/definizioni); Fattori della varietà → **menta** (esempi: influenze, ambienti); Tutela e riconoscimenti → **lilla** (conseguenza della tutela).
- Mappe 2–5: tutte le regioni → **menta** (esempi e opere: prodotti e piatti). Celeste non usato (nessuna data o sequenza). I colori dell'originale (blu/verde/arancio/viola per regione) non hanno un significato, quindi non sono stati riprodotti.

## Voci (file `voci_mappe.json`, aggiunte a `scambio/<TAG>/testi_voci.json` sul ramo `voci-<TAG>`)
MAPPA_1_MADE_IN_ITALY (~52 s), MAPPA_2_NORD_OVEST (~43 s), MAPPA_3_NORD_EST (~31 s), MAPPA_4_CENTRO_ITALIA (~46 s), MAPPA_5_SUD_E_ISOLE (~65 s). Stima a 2,5 parole/s: **non misurata**.
Ogni mappa: «La domanda: …», poi il centro, poi un riquadro alla volta nell'ordine `ordine` del JSON (centro, sopra da sinistra a destra, sotto da sinistra a destra; scelto da me, l'originale non dà un ordine). In ogni `mappaN.json` il campo `voce_frasi` dà, per ogni riquadro, la frase che lo legge, per allineare i tempi con la trascrizione.
Regole applicate nel testo voce:
- Numeri in lettere («Articolo nove della Costituzione»); simboli e abbreviazioni: «Art.» → «Articolo».
- **Sigle DOP, IGP, STG spiegate ogni volta** («Fontina DOP, cioè denominazione di origine protetta»; STG = specialità tradizionale garantita; UE = Unione Europea): sono parole in più rispetto alla mappa, aggiunte **solo nella voce** per il §5 (il testo sullo schermo resta quello della prof) e prese dal quiz 1 della lezione. La master può togliere le ripetizioni se vuole accorciare.
- **UNESCO non è spiegata** (nel materiale non c'è l'espansione): decide la master.
- Nomi stranieri/dialettali come scritti: Spätzle, Goulash, Jambon de Bosses, Cjarsons, 'Nduja, Pasta cu' muddica, Culurgiones, Italian sounding, Made in Italy. Da controllare in ascolto.
- Mai il nome della docente.

## Anomalie nel materiale della prof (riportate come sono)
- Trentino-Alto Adige è nella mappa «Nord Italia occidentale», mentre geograficamente è Nord-Est. Lasciato come l'ha fatto lei; il video attuale tratta Nord-Ovest (argomento 2) come Valle d'Aosta, Piemonte, Liguria, Lombardia, quindi la mappa 2 mostra anche il Trentino-Alto Adige non spiegato in quell'argomento: **la master verifichi se va portato a Sara**.
- Mappa 4 «Centro Italia» include Abruzzo e Molise, che nel video sono nell'argomento 5; la mappa 5 include Campania e Puglia (argomento 5). Per questo le mappe 4 e 5 cadono dopo AP5 e AP6.
- Mappa 1: la sezione «Certificazioni UE» nell'originale ha solo le tre sigle DOP, IGP, STG senza spiegazione; nell'originale il riquadro è più grande del testo (sigle in corpo molto piccolo).
- Mappa 3 originale: «Tiramisù» ultimo del Veneto è tagliato dal bordo del riquadro; parola presente.
- Nell'originale Mortadella di Bologna e Parmigiano Reggiano non hanno la sigla DOP/IGP: lasciato così.
- Dispensa/mappe finali: nessun PDF A4 con copertina «MAPPE» fatto in questa fase.

## Cosa NON è verificato
- Nessun confronto automatico testo originale / vettoriale (solo a occhio, con ingrandimento).
- Voci non generate, durate stimate, non misurate; pronuncia non ascoltata.
- `mappa_pagina.pdf` è la pagina intera 1920×1080 della mappa (non l'A4 con copertina «MAPPE»): il PDF delle mappe va fatto alla fase di montaggio.
- Nessun controllo del montaggio: il piano di inserimento (`piano_inserimento.json`) usa i tempi di `timeline_Parte1.json` del ramo revisione, non ho riaperto il video.
- La mappa finale della lezione non è fatta: proposta nel piano.
