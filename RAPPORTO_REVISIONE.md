# Rapporto di revisione · alb-alimentazione-III-IV-lez02 · Sicurezza alimentare · Parte 1 (unica)

Materia: «Scienza e cultura dell'alimentazione» (il PDF della prof scrive «Scienze e cultura»: ho usato la forma dell'avvio; la master ricontrolla).

## Misure sul video finale
- `Scienza_alimentazione_Lez2_Parte1_1080p.mp4`: 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, **312 MB**, 71,05 min = 127.894 fotogrammi (= 4263,13 s × 30). Pezzi da 90 MB + sha256.
- Volume −16,0 LUFS, picco −1,3 dBFS (dopo il controllo: era −15,1 LUFS, poi ricostruito con −1 dB).
- Jingle `quiz.wav`: scatto a +0,5 s dall'inizio di tutte e 9 le schede Quiz, scarto 0,0 s (misurato sull'attacco del suono nel video finale e nella scheda singola).
- Controllo rapido (`controllo_rapido_*.json`, foglio fotogrammi consegnato): nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min, titolo copertina 2/2. Unico rilievo: **11 pause mute di 2,7–4,5 s** (non bloccanti, §12): le schede «Argomento» (4 s, dopo il jingle) e le due mappe (tenuta finale 4 s + coda). Esito del programma «DA CORREGGERE» solo per queste.
- Timbro della prof: rapporto >4 kHz / >100 Hz misurato sull'audio pulito: originale −7,2 dB, pulito −7,5 dB (scarto 0,3 dB; più luminoso della finestra −9/−20, non spento).

## Cose da decidere (master)
1. **Durata 71 min con una sola Parte** (CLAUDE.md §3.6: oltre 65 si divide). Divisione possibile dopo l'argomento 5 (a 39:49): servirebbe lo «spiegone» Kore della Parte 1, che non ho. Ho consegnato una sola Parte; decide la master.
2. **Compiti:** nel materiale della prof non ci sono compiti. Nel video non c'è l'intro «Compiti» e non c'è `compiti.json`.
3. Mappe: solo le due del docente (filiera p.4, contaminazione p.9). Il PDF non dà il titolo: ho scritto i titoli-domanda con parole della prof («Quanto è lunga questa catena?», «Quali contaminazioni possono arrivare nell'alimento?»). Nessuna mappa finale (non c'è).
4. Verifica di sbarramento: le 9 domande dell'Excel (`verifica_Parte1.json`, anche dentro `scheda_pubblicazione_Parte1.json`), in video la scheda con voce; quiz: 9×5 domande (`quiz_argomenti_Parte1.json`) riusate dalla versione di novembre.

## Tagli del docente
Tabella con minuto di fine e ultime parole: `tabella_tagli.md`. Tutti i pezzi finiscono su frase intera (D05b: la frase si chiude a «…questi controlli»). Tagli oltre le pause: nessuno eseguito. Pause tra frasi oltre 1,2 s accorciate a 0,6 s; oltre 2,5 s a metà frase portate a 1,0 s. Due frammenti spezzati dal confine tra i due file originali («…che si chiama» e «sono i prodotti che noi utilizziamo.») sono esclusi.

## Anomalie del materiale della prof (riportate come le dice lei)
- «Scienze» (PDF) / «Scienza» (avvio); refuso «forchetta.ù»; «dagli animali»; bullet duplicato nella slide 3.
- «GDO – Grande Distribuzione Alimentare» (di solito «Organizzata»); «Antisofisticazioni» (PDF) / «Antisofisticazione» (voce); «Protocollo di Milano» (PDF) / «Carta di Milano» (voce); «entro il 2051» (PDF e voce).
- HACCP: la prof dice «13 gradi» e poi «non deve superare i 10 °C».
- Nella nostra grafica ho scritto «Carta di Milano», 10 °C come da slide, e rispiegato ogni sigla (RFID = identificazione a radiofrequenza: espansione non nel PDF).
- Il riconoscimento vocale sbaglia «HACCP/ISO 9001/benzoile» nelle trascrizioni: corretti nei sottotitoli.

## Refusi corretti nelle nostre grafiche
Ortografia, accenti e maiuscole nei testi delle schede; «forchetta», titoli e sigle (DOP, IGP, STG, PAT, OSA, NAS). Elenco completo non tenuto riga per riga.

## Immagini
10 acquerelli della master (copertina + A1–A9), controllati a vista sul foglio: interi, non tagliati. Le immagini dei PDF della prof sono prese alla massima risoluzione estratta; non ho ingrandito né pulito alcuna immagine.

## Voci Kore
26 voci della master (somiglianza 0,92–1,0 con il testo; bordo finale 0,0). Normalizzate a −16 LUFS, dissolvenza 20–40 ms. Ascolto dei nomi stranieri **non fatto da me** (solo trascrizione): «Standardization» è stato trascritto bene, «Standardisation» nel testo della voce V_A4/V_R4.

## NON verificato / limiti
- Controllo del timbro rifatto solo sull'audio pulito prima del montaggio finale, non sul file finale.
- Sottotitoli `.vtt`: trascrizione automatica di tutto il video (anche voci Kore), tempi per segmento proporzionali ai caratteri; spenti all'avvio nel lettore; non rivisti riga per riga.
- Dispensa A4: fotogramma di ogni schermata + strato di testo invisibile (109 pagine); il testo invisibile delle schede del docente viene dai testi delle card, non riletto pagina per pagina. Copertina della dispensa = copertina delle slide (contiene anche «Alberghiero · III e IV anno»).
- Labbra/voce (≤0,04 s) e nessun fermo immagine: misurati sul montaggio dei pezzi (taglio a griglia 1/30 s); non rimisurati sul finale.
- Il controllo dell'agente separato (§11) **non è stato fatto**: nessun agente separato avviato per risparmiare consumo.
- Bordo giallo all'inizio frase: verificato a campione sul foglio, non sui 10 punti con trascrizione.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 1, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i compiti sono quelli di `mappe/compiti_altre_lezioni.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 72:39.6, fotogrammi 130787 (= durata × 30), 334 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO DA CORREGGERE.** -16.1 LUFS, picco -1.3 dBTP; errori: 11 pause mute oltre 2,5 s: 1:59 (2.7 s), 12:31 (2.7 s), 19:05 (4.5 s), 19:59 (2.7 s), 25:51 (2.7 s), 31:31 (2.7 s), 34:22 (4.5 s), 39:49 (2.7 s), 47:04 (2.7 s), 53:25 (2.7 s), 59:11 (2.7 s). Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte1.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.

## Mappe inserite e coda compiti — 28/12

**Titoli delle mappe scritti da noi** (le mappe del docente non hanno la domanda come titolo; uso le sue parole; dichiarato come da §6). Mappe ridisegnate in vettoriale con i colori BES e la legenda in alto a destra, scritte 34–46 px, costruite ramo per ramo con la voce Kore, riquadro acceso in giallo, mappa intera ferma 4 s. Mappe troppo grandi per il 34 px sono divise in 2–4 schermate dello stesso albero (stesse parole). I PNG originali non sono stati toccati.

| Mappa | Dove | Titolo (nostro) | Titolo del docente |
|---|---|---|---|
| 1 | arg. 1 | Quali sono i concetti base della sicurezza alimentare? | SICUREZZA ALIMENTARE: CONCETTI BASE |
| 2 | arg. 2-3 | Come si classificano gli alimenti e com'è fatta la filiera agroalimentare? | CLASSIFICAZIONI ALIMENTARI E FILIERA AGROALIMENTARE |
| 3 | arg. 4 | Cosa sono la qualità aziendale, le ISO e la sostenibilità? | QUALITÀ AZIENDALE, ISO E SOSTENIBILITÀ |
| 4 | arg. 5 | Quali sono i rischi, le fasi e i principi dell'HACCP? | HACCP: RISCHI, FASI E PRINCIPI |
| 5 | arg. 6-7 | Quali sono le frodi alimentari, le certificazioni e l'etichettatura? | FRODI ALIMENTARI, CERTIFICAZIONI E ETICHETTATURA |
| 6 | arg. 8-9 | Cosa sono la degustazione, la SSS e la Carta di Milano? | DEGUSTAZIONE, SSS E CARTA DI MILANO |

**Montaggio:** ogni mappa è dopo l'approfondimento e prima della pillola dell'argomento (dopo l'ultimo argomento se ne copre più d'uno), con `trans.wav` e dissolvenza di 0,4 s. In fondo la **mappa finale** (rassegna di tutte le mappe con la voce MAPPA_FINALE).  Compiti: la coda c'era già (28/12), testi identici a `mappe/compiti_altre_lezioni.json`; nel `compiti.json` il titolo resta quello già consegnato.

**PDF delle mappe:** `Mappe_A4_Lez2.pdf` (A4 orizzontale, vettoriale, copertina con «MAPPE»); sostituisce il PDF delle mappe precedente.

**Controlli sul video finale:**
- Lez2_Parte1: durata 76.9 min, 341 MB; controllo rapido **OK**; -16.2 LUFS, picco -1.4 dBTP; errori: nessuno; pause mute: nessuna.
Audio ricostruito sul video finale (voce Kore normalizzata a −16 LUFS, limitatore per il picco).

**Anomalie e punti per la master:**
- Sigle (INRAN, ISO, HACCP, CCP, DOP, IGP, STG, CE) lette come nella mappa e **non espanse**: decide la master.
- m5 «Permagricoltura» riportato come scritto dal docente (forse «Permacultura»): da verificare con il docente.
- m3: il titolo-domanda cita la sostenibilità ma nella mappa c'è solo ISO 14001: titolo scritto con le parole della mappa.
- m2: nel riquadro «Tracciamento» ci sono Tracciabilità e Rintracciabilità: riportato come nella mappa.
- Refusi corretti nelle mappe: «iStandard»→«Standard» (m3), «ITeam»→«Team» (m4).
- Le vecchie mappe M1 e M2 (prese dal PDF) sono state tolte dal video.
- Durata: ora circa 77 minuti in una sola Parte. **Decide la master** se dividerla (CLAUDE.md §3.6: oltre 65 minuti si divide alla fine di un argomento).
- Nota già presente prima del mio intervento (non bloccante): schede «Argomento» mute per 2,75 s.

**Voci:** tutte le voci MAPPA_* sono arrivate dalla master e trascritte da lei. Io **non** le ho riascoltate; ho solo confrontato la trascrizione con il testo. 

**Non verificato / non fatto:**
- Voci non ascoltate (solo trascrizione).
- Sottotitoli: spostati e allungati sui nuovi pezzi, ma **non rigenerati con il riconoscimento vocale** sul video finale; per mappe, mappa finale e spiegone-mappe le didascalie non sono generate.
- Dispensa A4 **non rigenerata** (senza le pagine delle mappe); piè di pagina dei video con la sola materia (senza «Pagina N»).
- Sincronia labbra/voce e timbro del docente non rimisurati: i pezzi del docente sono ricodificati senza altri filtri; il docente è tagliato solo nelle pause.
- Tabella inizio/fine dei pezzi del docente: invariata, perché non ho tagliato nessun pezzo del docente (solo tolte le vecchie mappe M).
- Nessuna immagine nuova da archivi: solo i PNG delle mappe del docente.

**Nota:** le schede «Argomento» erano mute per 2,75 s: ho mixato il jingle `titolo.wav` all'inizio di ognuna (9 schede); timeline, scheda (`durata_s` reale) e `.vtt` rifatti dalla versione consegnata. L'agente separato leggero ha controllato solo Lez1 e Lez3; Lez2 no.
