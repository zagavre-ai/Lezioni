# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Giacche» · Parte 1

**STATO: consegna con residui dichiarati** (cartamodelli, sottotitoli, controlli non fatti: vedi «NON verificato»). Le sei voci `_R2` sono arrivate e montate.

## Cosa c'è
- (v1; la consegna attuale è `_v2`, vedi «Correzioni 28/12») Video unico, 55 min, 1920×1080, 30 fps, 342 MB circa, in pezzi da 90 MB con sha256. Una sola Parte (sotto i 65 min).
- Sigla 15 s, copertina «Giacche», 8 argomenti (titolo con jingle, docente nel tondo con card intere, approfondimento Kore con acquerello, cartamodello vettoriale per le giacche, pillola di ripasso, quiz da 5 domande), glossario, ripasso finale, verifica di sbarramento (7 domande dal test Excel, soglia 80%), sigla finale con avviso diritti, intro «Compiti», compiti letti da Kore con bordo giallo.
- Nessuna mappa: i file della docente sono «NO MAPPE», ogni argomento chiude con la pillola.
- `compiti.json`, `quiz_argomenti.json` (quiz da approvare dalla master), `verifica_sbarramento.json` (7 domande, tutte le opzioni del test; nel video 4 opzioni), `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `.vtt`, dispensa A4 con testo invisibile.

## Controlli eseguiti (misurati)
- `controllo_rapido.py`: **ESITO OK** (LUFS −16,7; picco −2,0 dBTP; nessuna pausa muta oltre 2,5 s; nessun nome nel piè di pagina; nessuna fascia; nessuna schermata ferma oltre 3 min). Foglio fotogrammi guardato: fondo bianco, schede blu a tutto schermo, tondo con fascia gialla, card a 40 px.
- Timbro della voce della docente (>4 kHz contro >100 Hz, 120 s di un tratto): originale −7,6 dB, finale −9,4 dB. Dentro il limite (−9…−20) ma al bordo; da riascoltare.
- Controllo vettoriale dei cartamodelli, fatto da un agente separato: vedi sotto.

## Cartamodelli: difetti trovati, corretti, residui
Trovati dall'agente separato (prima versione): contorni blu notte spessi al posto di azzurro/rosa con filo scuro; orli pieni diventati blu notte; contorni incompleti (copertura 45–95%); titoli arancioni e nomi dei pezzi assenti; due titoli troncati spuri; 5 pezzi oltre 2 px (fino a 3,0 px a 4×).
Corretti: colore del contorno ripreso dall'originale, titoli arancioni e nomi dei pezzi riletti con OCR e riscritti nel vettoriale, titoli troncati eliminati.
**Residui, non verificati di nuovo da un secondo controllo:** scarto massimo fino a 3 px su 5 pezzi (soglia 2 px curve, 1,5 px rette non rispettata, le rette non sono state misurate a parte); tacche minute non tutte riprodotte; nomi dei pezzi dall'OCR, non confrontati uno a uno con l'originale; l'elenco puntato sotto le figure non è riprodotto. **Il controllo al millesimo richiesto non è concluso: propongo di passarlo a un'altra chat.** Inoltre i cartamodelli compaiono negli inserti dopo la spiegazione, non sotto le slide della docente mentre parla.

## Voci rifatte (R2): trascritte e confrontate con i testi, ora a posto (restano solo errori della mia trascrizione automatica; i codici GI1a–GI1d in P_A8 non sono chiari nella trascrizione, da ascoltare)
Difetti delle voci originali:
`A1_APPROF` (Kore legge il prompt di stile), `R_FINALE` (frammento «besse ripassiamo»), `COMPITI` («Terzo compito» due volte; «v v» storpiato), `A6_APPROF`, `P_A6`, `P_A8` (sigla «v v» letta «www», codici GI1c/GI1d inghiottiti). 

## Anomalie nel materiale della docente
- Materia: «Tecnico Sistema Moda» nel PDF, «Tecnico Istituto Moda» nel prompt di avvio. Ho usato «Laboratori tecnologici ed esercitazioni».
- ~0:02 «corpini/colpini» (incerto, card: «corpini»); ~5:33 «strutturate» probabilmente «destrutturate»; ~1527–1530 la docente sembra dire «plastron» per il Chanel mentre il PDF dice che non serve (voce e pillola seguono il PDF); «pesistica differenza» riscritto «differenza di peso» nella card T8; la card a 797,8 s non riporta «Quindi iniziamo adesso».
- Il modello Gonna ha «Prof.ssa Piera Caputi» nel piè di pagina: qui solo materia e numero di pagina (CLAUDE.md). I numeri pagina sono solo sulle slide della docente (1–61).

## Tagli (nessun taglio grosso, propongo, decide Sara)
Pezzi della docente interi: T1 2,0–270,4 · T2 271,3–492,1 · T3 492,9–797,2 · T4 797,8–982,9 · T5 983,6–1195,4 · T6 1196,2–1388,2 · T7 1389,6–1539,1 · T8 1539,7–1831,3 (secondi dell'originale). Pause accorciate solo in 4 punti.

| Pezzo | Fine | Ultime parole (trascrizione) | Frase finita |
|---|---|---|---|
| T1 | 4:30 (originale) | …ripeto del corso del nostro tempo. | sì |
| T2 | 8:12 (originale) | …questo caso possa essere consona ovviamente alla vendita. | sì |
| T3 | 13:17 (originale) | …tra i 2 gradi e i 3 gradi. | sì |
| T4 | 16:22 (originale) | …naturale del nostro braccio. Arriviamo quindi alle varianti. | sì |
| T5 | 19:55 (originale) | …consono alla realizzazione di questa tipologia di giacca. | sì |
| T6 | 23:08 (originale) | …deriva della strutturazione stessa con il dritto filo. | sì |
| T7 | 25:39 (originale) | …ottimale ovviamente la figura di chi lo indossa. | sì |
| T8 | 30:31 (originale) | …quindi dedicato ad una maggiore sezione di pubblico. | sì |

## NON verificato
- Sincronia labbra/voce (non misurata: audio e video del pezzo derivano dallo stesso taglio).
- Controllo separato §11 (agente leggero su foglio e json): nessun difetto bloccante; non verificabili da lui: schede titolo e copertina (non sul foglio), avviso diritti, pixel dei 40 px. Rapporto `controllo_separato.md`. Il difetto segnalato di testo a filo del bordo card (sovrapposizione di card) è stato corretto e il video rifatto.
- `controllo_jingle.py` e `controllo_finale.py` (non lanciati: richiedono percorsi del vecchio kit).
- Verifica: soglia 80% = almeno 6 risposte giuste su 7 (nel video e nel json).
- Quiz da approvare dalla master (`quiz_argomenti.json`).
- Voci Kore: nomi stranieri e numeri controllati solo con la mia trascrizione, non ascoltati.
- Sottotitoli: bozza dalla trascrizione automatica con tempi proporzionali per frase, NON fatta col sub_finale.py (manca la sua libreria): da rifare sul video finale. Nella trascrizione restano errori (es. «colpini»).
- Dispensa: 85 pagine A4 orizzontale = fotogrammi del video (copertina + slide finali di ogni schermata); testo invisibile da OCR italiano (non riletto).
- Acquerelli piccoli nello schermo degli approfondimenti (immagine intera con margine, ma poco grande).

---
## Correzioni 28/12 (consegna `_v2`)

**Difetto BLOCCANTE (controllo B):** dopo la sosta, nei quiz compariva «✓ Risposta giusta: X» con l'opzione giusta in giallo e le altre attenuate; stesso schema nella verifica di sbarramento.

**Verificato (su tutto il video, non solo sui due fogli):** compariva in **tutte** le schede: Q1–Q8 (5 domande ciascuna, 40 risposte rivelate) e nella verifica (7 domande su 7). Lo schema era identico: a circa 2,3 s dalla fine di ogni domanda, scatto secco con bordo giallo sull'opzione giusta, altre opzioni attenuate, scritta «Risposta giusta» in basso a sinistra (la verifica ha 4 opzioni e domande su 2 righe, stessa cosa).

**Fatto:** ho tolto la rivelazione da tutti i quiz (Q1–Q8, 40 domande) e da tutta la verifica (7 domande). Ora le opzioni restano tutte uguali, senza bordo giallo, senza attenuazione, senza «Risposta giusta», fino al cambio domanda/scheda (compresa la dissolvenza a nero finale). Le sorgenti delle scene dei quiz di questa lezione non sono sul repository, quindi **non ho ri-reso le schede**: ho ricostruito i fotogrammi dopo lo scatto dal video stesso, con questo metodo (**ripiego dichiarato**): per ogni fotogramma con rivelazione, la zona delle opzioni e la riga «Risposta giusta» sono sostituite con le opzioni del fotogramma immediatamente precedente lo scatto (senza rivelazione), mantenendo dal fotogramma originale lo sfondo animato blu (correzione di luminosità), la domanda, l'intestazione, la barra gialla del tempo e le dissolvenze. Fotogrammi toccati: 3.650 circa (Q1–Q8: 366–386 ciascuno; verifica: 650).
- **Stessa durata:** 3277,11 s video, 98.303 fotogrammi, 3277,17 s audio, identici a prima. Pagina e soste non toccate (timeline e scheda ricopiati identici in `_v2`).
- **Audio identico:** flusso AAC copiato senza ricodifica; md5 uguale al v1 (voce domanda, jingle quiz a +0,5 s e transizioni non toccati). Tutto il video fuori dalle 9 schede è copiato byte per byte (nessuna ricodifica); sono ricodificati (x264 veryfast CRF 19) solo i fotogrammi delle 9 schede e il loro gruppo di fotogrammi. I tempi dei fotogrammi (pts) sono identici all'originale.
- Peso 343 MB, 1920×1080, 30 fps.

**Verificato:**
- Controllo automatico su **tutti i fotogrammi** delle 9 schede del video finale (giallo nel riquadro opzioni e nel punto di «Risposta giusta»): 0 fotogrammi con rivelazione (Q1–Q8 e verifica); decodifica completa del video finale senza errori.
- Foglio 1 fps della verifica (7 domande) e dissolvenza finale di Q1 guardati: nessuna risposta visibile, nessuna cucitura visibile.
- `controllo_rapido.py` sul finale: **ESITO OK** (−16,7 LUFS, picco −2,0 dBTP, nessuna pausa muta, nessun nome nel piè di pagina, nessuna fascia, nessuna schermata ferma oltre 3 min). Foglio `foglio_fotogrammi_..._v2.jpg` guardato: i due quiz del foglio (12:31, 42:06) non mostrano la risposta.

**NON verificato / limiti:**
- Il controllo leggero «separato» del §11 **non è stato fatto da un agente diverso**: l'ho fatto io, in modo automatico su tutti i fotogrammi dei quiz più i campioni visivi sopra. Non ho guardato uno per uno i fotogrammi dei quiz: il ripiego può lasciare differenze minime di sfondo nella zona opzioni (non viste nei campioni). Se la master vuole, un agente separato riguarda i 9 quiz.
- Gli altri difetti MIGLIORIA del controllo B (sovrapposizione opzioni B/C a 53:12, scheda a 52:57 senza opzioni, «Grazie per l'attenzione» su nero, ecc.) **non sono stati toccati** (non bloccanti).
- Dispensa e sottotitoli non toccati: la dispensa non contiene schede quiz.
- File: `Laboratori_tecnologici_ed_esercitazioni_Giacche_Parte1_1080p_v2.mp4` in pezzi da 90 MB (`.parte_00–03`), `.sha256` (file intero e pezzi; ricomposizione con cat verificata), `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json` (durate invariate, ricopiati), `controllo_rapido_..._v2.json`, `foglio_fotogrammi_..._v2.jpg`, `compiti.json`. Rimossi dal ramo i pezzi del v1.
