# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Giacche» · Parte 1

**STATO: BOZZA, NON DEFINITIVA.** Sei voci Kore sono da rifare (vedi sotto, nomi `_R2`): finché non arrivano, il video non va caricato. Tutto il resto è montato e controllato.

## Cosa c'è
- Video unico, 55 min, 1920×1080, 30 fps, 342 MB circa, in pezzi da 90 MB con sha256. Una sola Parte (sotto i 65 min).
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

## Voci da rifare (confrontate con i testi, scritte alla master)
`A1_APPROF` (Kore legge il prompt di stile), `R_FINALE` (frammento «besse ripassiamo»), `COMPITI` («Terzo compito» due volte; «v v» storpiato), `A6_APPROF`, `P_A6`, `P_A8` (sigla «v v» letta «www», codici GI1c/GI1d inghiottiti). Il montaggio usa i file `_R2` appena ci sono.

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
- Controllo agente separato del §11 sul foglio (non fatto: attendo le voci R2).
- `controllo_jingle.py` e `controllo_finale.py` (non lanciati: richiedono percorsi del vecchio kit).
- Voci Kore: nomi stranieri e numeri controllati solo con la mia trascrizione, non ascoltati.
- Sottotitoli: bozza dalla trascrizione automatica con tempi proporzionali per frase, NON fatta col sub_finale.py (manca la sua libreria): da rifare sul video finale. Nella trascrizione restano errori (es. «colpini»).
- Dispensa: pagine = fotogrammi del video (84 + copertina), formato 832×588 pt circa (rapporto A4, non esattamente 842×595); testo invisibile da OCR.
- Acquerelli piccoli nello schermo degli approfondimenti (immagine intera con margine, ma poco grande).
