# RAPPORTO_REVISIONE · Scienza e cultura dell'alimentazione · «Il mondo dell'alimentazione»
Tag: alb-alimentazione-III-IV-lez01 · Prof.ssa Caputi · 2 Parti (Parte 1: 48,9 min; Parte 2: 31,0 min)

## Esito dei controlli
- `controllo_rapido.py` sul video FINALE: **ESITO OK** su entrambe le Parti (json e foglio dei fotogrammi in consegna; foglio guardato).
- Parte 1: −16,6 LUFS, picco −1,9 dBTP, nessuna pausa muta oltre 2,5 s. Parte 2: −16,5 LUFS, picco −3,0 dBTP, nessuna pausa muta.
- Scatto del quiz (`controllo_jingle.py`): scarto +0,002 s su tutti gli 8 quiz.
- `controllo_finale.py`: fotogrammi = durata × 30 su entrambe le Parti; Parte 2 senza fermi immagine; Parte 1 un solo fermo di 1,1 s nel pezzo D4 a 36:03 circa (una pausa della docente quasi immobile: DA GUARDARE). Sottotitoli Parte 1: 79% di attacco entro 0,3 s (misura con 24 punti). Il messaggio «quiz: jingle di riferimento non trovato» è del programma, che non trova il suo file: il controllo dello scatto l'ho fatto io col `quiz.wav` del kit.
- Difetto trovato e corretto prima di consegnare: la prima giunzione dei pezzi lasciava buchi nei tempi del video (schermo bianco per decine di secondi all'inizio dei pezzi della docente). Giunzione rifatta, ora senza buchi.
- Peso: Parte 1 circa 176 MB, Parte 2 circa 121 MB. Una sola codifica. Sottotitoli `.vtt` rifatti sul video finale.
- Dispensa A4 (Parte 1: 63 pagine, Parte 2: 36) con strato di testo invisibile; PDF delle mappe (Parte 1: 2 mappe).

## Fine di ogni pezzo della docente (ultime parole, frase finita)
| Argomento | Fine | Ultime parole | Frase finita |
|---|---|---|---|
| intro | 0:50 | tale appunto, da poter utilizzare questi nuovi alimenti. | sì |
| 1 | 3:30 | più corretta verso quella che è l'alimentazione stessa. | sì |
| 2 | 8:36 | a produrre energia e le andiamo ad utilizzare. | sì |
| 3 | 18:04 | per esempio ripeto la conservazione con metodi naturali. | sì |
| 4 | 29:28 | Um | sì (dopo «Um» di esitazione) |
| 5 | 39:06 | 40% e il 30% invece dedicato alla cena. | sì |
| 6 | 48:25 | anche per chi ci circonda e per l'ambiente. | sì |
| 7 | 57:14 | che non vanno bene per la salute mondiale. | sì |
| 8 | 61:01 | all'interno del nostro organismo per riuscire ad assimilarli. | sì |

## Struttura
- Parte 1: sigla, copertina e introduzione della docente, argomenti 1–5. Parte 2: sigla, spiegone, argomenti 6–8, glossario, ripasso finale, verifica di sbarramento (test Excel della docente, `test_finale.xlsx`, soglia 80%), sigla finale. Compiti: la docente non ne ha dati, quindi niente `compiti.json`.
- Totale 80 min circa: la docente da sola fa 61 min, oltre i 65 si divide. **Ogni Parte è sotto i 50 min** (48,9 e 31,0): non si allunga.
- Pause della docente oltre 1,2 s accorciate a 0,6 s (12 in tutto il video). Nessun fermo immagine della docente.

## Non verificato / da fare dalla master
- Voci Kore: non ho riascoltato le voci né misurato i bordi (la master ha il suo `controllo_voci.json`). Ho solo letto le somiglianze: sotto 0,92 AP2 0,917, AP3 0,889, MAP2 0,829, PI3 0,886. Le differenze lette nelle trascrizioni sembrano errori del riconoscimento (Appert, Pasteur, «chilocalorie per grammo»), non della voce: **da ascoltare**.
- Non fatto: controllo severo del timbro sul video finale. Misurato sul solo parlato: originale circa −8,1/−8,9 dB, elaborato −7,3/−9,5 dB (più brillante dell'intervallo −9…−20 già nell'originale).
- Non fatto: agente separato del §11 e misura del sincrono labbra (audio e video della docente sono presi insieme dalla stessa sorgente).
- Inserti con voce RITORNO a metà argomento: non fatti. Gli schermi restano sotto i 90 s fermi.

## Decisioni per la master
1. Titolo delle mappe: la docente non ha messo la domanda. Scritti con sue parole: «Che differenza c'è tra alimentazione e nutrizione?» e «Come funziona il metabolismo energetico?».
2. Mappa finale della lezione: non c'è una mappa della docente, quindi non è stata fatta. Argomenti senza mappa chiusi con la pillola.
3. Sulla copertina «Alberghiero · III e IV anno» è scritta mia: confermare o togliere.
4. Quiz riusati dalla consegna di novembre: da approvare.
5. Tre card oltre 60 s (62, 65, 60 s): difetto non bloccante.
6. Immagini non usate perché non dette dalla docente: Leonardo, righe del tempo di Galileo e Liebig.
7. Tagli oltre le pause: nessuno fatto. Si propone solo di valutare l'argomento 4 (11 min circa) se Sara vuole una lezione più corta.

## Anomalie nel materiale della docente (non toccate nel parlato)
- Pasteur: detto 1862, nel PDF 1880. Adolescenti: «almeno il 50%» di glucidi, poi 55% (PDF 55%). Grassi trans e colesterolo 300 mg a voce confusi. UNICEF: sede Parigi (PDF/docente). ATP, NAD, FAD nella mappa senza spiegazione.
- Refusi del PDF corretti nelle nostre slide: «20018» → 2018, «latto vegetariana» → latto-vegetariana, «Agricolture» → Agriculture, «alimentazioni», «italian».

## Fonti immagini
Solo il PDF della docente (alta risoluzione, ingrandite e ripulite) e gli acquerelli generati dalla master (`IMG_COPERTINA`, `IMG_A1–A8`).

## Aggiornamento 28/12 · Coda «Compiti» (Parte 2, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i compiti sono quelli di `mappe/compiti_altre_lezioni.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 32:40.8, fotogrammi 58822 (= durata × 30), 134 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.5 LUFS, picco -2.1 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte2.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.
