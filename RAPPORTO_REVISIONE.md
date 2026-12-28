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

## Mappe inserite e coda compiti — 28/12

**Titoli delle mappe scritti da noi** (le mappe del docente non hanno la domanda come titolo; uso le sue parole; dichiarato come da §6). Mappe ridisegnate in vettoriale con i colori BES e la legenda in alto a destra, scritte 34–46 px, costruite ramo per ramo con la voce Kore, riquadro acceso in giallo, mappa intera ferma 4 s. Mappe troppo grandi per il 34 px sono divise in 2–4 schermate dello stesso albero (stesse parole). I PNG originali non sono stati toccati.

| Mappa | Dove | Titolo (nostro) | Titolo del docente |
|---|---|---|---|
| 1 | arg. 1 | Che differenza c'è tra alimentazione e nutrizione? | ALIMENTAZIONE E NUTRIZIONE: DIFFERENZA FONDAMENTALE |
| 2 | arg. 2 | Com'è composto il corpo umano e che cos'è il metabolismo? | COMPOSIZIONE DEL CORPO UMANO E METABOLISMO |
| 3 | arg. 2 | Che cos'è il metabolismo energetico? | METABOLISMO ENERGETICO |
| 4 | arg. 3 | Qual è la storia dell'alimentazione? | STORIA DELL'ALIMENTAZIONE |
| 5 | arg. 3 | Quali sono le figure storiche della scienza dell'alimentazione? | SCIENZA DELL'ALIMENTAZIONE: FIGURE STORICHE |
| 6 | arg. 4 | Quali requisiti servono per definire un alimento? | REQUISITI PER DEFINIRE UN ALIMENTO |
| 7 | arg. 4 | Come si classificano gli alimenti? | CLASSIFICAZIONE DEGLI ALIMENTI |
| 8 | arg. 4 | Quali sono i cinque gruppi alimentari della classificazione INRAN? | CLASSIFICAZIONE INRAN (5 GRUPPI ALIMENTARI) |
| 9 | arg. 4 | Quali sono gli alimenti accessori? | ALIMENTI ACCESSORI |
| 10 | arg. 5 | Come si calcolano il fabbisogno energetico e l'IMC? | FABBISOGNO ENERGETICO E IMC |
| 11 | dopo arg. 6 (Parte 2) | Che cosa sono fabbisogno, LARN, distribuzione calorica e linee guida? | FABBISOGNO, LARN, DISTRIBUZIONE CALORICA E LINEE GUIDA |
| 12 | dopo arg. 8 (Parte 2) | Che cosa sono diete, sostenibilità ed enti di riferimento? | DIETE, SOSTENIBILITÀ E ENTI DI RIFERIMENTO |

**Montaggio:** ogni mappa è dopo l'approfondimento e prima della pillola dell'argomento (dopo l'ultimo argomento se ne copre più d'uno), con `trans.wav` e dissolvenza di 0,4 s. In fondo la **mappa finale** (rassegna di tutte le mappe con la voce MAPPA_FINALE). Nella Parte 2 lo spiegone ripassa le mappe della Parte 1 (voce SPIEGONE_MAPPE). Compiti: la coda c'era già (28/12), testi identici a `mappe/compiti_altre_lezioni.json`; nel `compiti.json` il titolo resta quello già consegnato.

**PDF delle mappe:** `Mappe_A4_Lez1.pdf` (A4 orizzontale, vettoriale, copertina con «MAPPE»); sostituisce il PDF delle mappe precedente.

**Controlli sul video finale:**
- Lez1_Parte1: durata 56.5 min, 209 MB; controllo rapido **OK**; -16.7 LUFS, picco -1.9 dBTP; errori: nessuno; pause mute: nessuna.
- Lez1_Parte2: durata 38.2 min, 162 MB; controllo rapido **OK**; -16.7 LUFS, picco -3.6 dBTP; errori: nessuno; pause mute: nessuna.
Audio ricostruito sul video finale (voce Kore normalizzata a −16 LUFS, limitatore per il picco).

**Anomalie e punti per la master:**
- Sigle nelle mappe (ATP, NADPH, FADH₂ in m3; INRAN in m8; LARN, FE in m11; CREA, SINU, MASAF, MIM, MUR, MIMIT… in m12): lette come nella mappa, **non espanse** da me perché la mappa del docente non le espande. Regola BES «ogni sigla si rispiega»: **decide la master** se aggiungere la spiegazione.
- m2: «97%» nella mappa, ma la somma delle voci dà 100%: riportato come lo dice il docente.
- m10: «40 → obesità grave» senza «≥»; nella mappa compare «tabella nel documento» che non è nella mappa: lasciati.
- m11: livello «Adulti (LARN 2014)» come nella mappa.
- m1 e m2 sostituiscono le mappe prese dal PDF (rimosse dal video: pezzi M vecchi, tagliati a frase intera, nelle pause).

**Voci:** tutte le voci MAPPA_* sono arrivate dalla master e trascritte da lei. Io **non** le ho riascoltate; ho solo confrontato la trascrizione con il testo. Lez01 MAPPA_3 (r 0,75): la trascrizione ha le formule scritte come simboli (CO2, H2O, ATP, NADPH); confrontando con il testo, la voce è intera dal titolo a «FADH2», formule lette lettera per lettera. Da ascoltare a orecchio.

**Non verificato / non fatto:**
- Voci non ascoltate (solo trascrizione).
- Sottotitoli: spostati e allungati sui nuovi pezzi, ma **non rigenerati con il riconoscimento vocale** sul video finale; per mappe, mappa finale e spiegone-mappe le didascalie non sono generate.
- Dispensa A4 **non rigenerata** (senza le pagine delle mappe); piè di pagina dei video con la sola materia (senza «Pagina N»).
- Sincronia labbra/voce e timbro del docente non rimisurati: i pezzi del docente sono ricodificati senza altri filtri; il docente è tagliato solo nelle pause.
- Tabella inizio/fine dei pezzi del docente: invariata, perché non ho tagliato nessun pezzo del docente (solo tolte le vecchie mappe M).
- Nessuna immagine nuova da archivi: solo i PNG delle mappe del docente.

**Difetti trovati dall'agente separato (non corretti, per la master):**
- Lez1 P2, glossario «Indice di massa corporea (IMC)»: il titolo su due righe tocca la riga di definizione (scheda già presente nel video consegnato).
- Mappe molto fitte (P1 arg. 3 «Qual è la storia…», P2 m10/m11): le scritte sono 34–46 px nella pagina, ma nel foglio sembrano piccole; dichiarato che m11 ha una schermata a 36 px.
- Timeline, scheda e `.vtt` della Parte 2 rifatti dopo un primo errore (doppia rimappatura); `durata_s` aggiornata alla durata reale in tutte le schede. Sottotitoli di mappe, mappa finale e spiegone-mappe non generati.
- `NOTA_compiti.txt` (vecchia, contraddiceva `compiti.json`) rimossa.
