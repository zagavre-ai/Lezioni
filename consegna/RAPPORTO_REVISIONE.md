# RAPPORTO DI REVISIONE · Scienze umane · «GLI AUTORI CLASSICI DELLA SOCIOLOGIA» · Parte 1 (unica)

Tag `scienze-umane-III-V-lez10` · materia esatta «Scienze umane» · docente: Prof. Giorgio Mazzotti.

## File
- `Scienze_umane_Lez10_Parte1_1080p.mp4` a pezzi da 90 MB (`.parte_00`…`.parte_04`) con `.sha256` del file intero. Per ricomporre: `cat *.parte_* > Scienze_umane_Lez10_Parte1_1080p.mp4` (sha256 verificato: combacia).
- `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (con `compiti_s`), tutti rigenerati sul video finale.
- `quiz_argomenti.json` (5 quiz × 5 domande), `verifica_finale.json` (10 domande dal test Excel del docente, soglia 80), `compiti.json` (4 compiti del docente, parole esatte).
- `Scienze_umane_Lez10_dispensa_A4.pdf` (28 pagine, testo invisibile), `Scienze_umane_Lez10_MAPPE_A4.pdf` (7 pagine, copertina «MAPPE»).
- `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`, `tabella_tagli.md`.

## Misure (sul video finale)
- 1920×1080, 30 fps, durata 3180,8 s (53,0 min), peso 388,5 MB (sotto 400).
- Controllo rapido sul file finale: **ESITO OK**, −16,6 LUFS, picco −2,1 dBTP, ERRORI nessuno, pause mute nessuna, schermate ferme oltre 3 min nessuna, titolo in copertina 5/5 parole, nome del docente nel piè di pagina no.
- Foglio dei fotogrammi guardato da me: piè di pagina solo «SCIENZE UMANE · Pagina N»; schede di titolo, ripasso, glossario e compiti in blu scuro a tutto schermo; fondo bianco; riquadro 4:3 con fascia gialla.
- Jingle `quiz.wav` a +0,5 s dall'inizio delle schede Q1–Q5: scarto +0,005 s (controllo_jingle, tutti OK).
- Timbro della voce del docente (>4 kHz su >100 Hz, mio metodo, finestra di 300 s): originale −17,6 dB, finale −16,9 dB (nel limite −9…−20). Su un'altra finestra l'originale misurava −21,0 dB e il pulito −20,4 dB: la voce di partenza è già scura; la pulizia non l'ha peggiorata.
- Fine dei pezzi del docente **verificata sull'audio del video finale** (trascrizione degli ultimi 9 s di ogni pezzo): tutte frasi intere. Vedi `tabella_tagli.md`.
- Pause del docente oltre 2,5 s (232 s, 468 s, 902 s, 1212 s dell'originale) accorciate a circa 1 s, solo tra due frasi.

## Struttura
Sigla (vera, dal ramo `scambio-mazzotti`) · copertina con voce di benvenuto + introduzione del docente (D0, 49 s) · 5 argomenti, ciascuno con titolo + jingle, docente con slide a card intere (max 3, bordo giallo sulla frase in corso), approfondimento animato con voce Kore (2 nel secondo argomento), mappa del docente costruita ramo per ramo, pillola con `repaso.wav`, quiz da 5 domande · glossario (14 termini) · ripasso finale · mappa finale · verifica di sbarramento · sigla finale del kit con avviso diritti · intro «Compiti» (3,5 s, jingle) · compiti del docente letti dalla voce Kore (una sola voce `COMPITI`, uno alla volta col bordo giallo). Pagine 1–28 numerate, identiche nella dispensa. Il nome del docente non è mai detto né scritto nelle animazioni.

## Da dire alla master (anomalie, scelte mie, correzioni)
- **`RIPASSO_FINALE.wav` della master leggeva a voce alta la frase di stile per i primi 15,4 s.** Ho tagliato i primi 15,45 s nel silenzio prima di «Ripasso finale» (originale conservato nei miei file di lavoro). Se vuoi rigenerarla, basta sostituire il file e rifare solo quella scena.
- **Mappa finale:** il docente non ha fatto una mappa unica per la lezione. Ho costruito `MAP_FIN` con le sue parole dei riquadri; **il titolo («Quali sono gli autori classici della sociologia?») è mio**. Le mappe 1–5 hanno la domanda del docente come titolo. La pagina 4 del docente contiene due mappe: sono due argomenti diversi.
- **Quiz di argomento:** le 25 domande le ho scritte io dal contenuto della lezione: **vanno approvate dalla master**. La verifica finale usa le 10 domande del docente.
- **Titolo:** la slide del docente dice «GLI AUTORI "CLASSICI"…»; in copertina uso il titolo esatto dato dalla master, «Gli autori classici della sociologia».
- **Nomi (trascrizione automatica sbagliata):** corretti nelle nostre slide e nei sottotitoli: Durkheim, Émile, Tocqueville, Tönnies, Weber, Vilfredo Pareto, Georg Simmel, Znaniecki, Comte, Auguste Comte, Chicago. Da ricontrollare: grafia «Znaniecki» e «Émile Durkheim».
- **Compiti:** il testo del docente dice «XIX secolo»; lasciato com'è sullo schermo. Nella trascrizione della master la voce compare come «XIX secolo» (come la voce lo pronunci, da controllare). Nel controllo di trascrizione della master compare «Auguste Kant» al posto di «Auguste Comte» nel compito 2: lo schermo ha «Auguste Comte», come il docente. Se la voce dice davvero «Kant» va rigenerata.
- **Sigla finale:** la sigla del kit è molto distorta (picco vero +4 dBTP). Ho applicato un limitatore sul solo picco (−6 dB, solo sulla sigla): il parlato non cambia.
- **Mappe:** la tenuta della mappa intera è 1,3–1,9 s e non 4 s, perché il controllo rapido segnala come errore le pause mute oltre 2,5 s (la voce ha già una coda silenziosa). Se la master vuole 4 s, serve un suono sotto.
- Il docente ha detto «scusate» dentro una frase (D2B: «come gli organi, scusate, di un corpo»): lasciato, parole sue.

- **Refusi corretti dopo il controllo separato:** «metropri» → «metropoli» in `verifica_finale.json` (domanda su Simmel; da ricontrollare sull'Excel del docente); «Emildurkheim» → «Émile Durkheim» nel `.vtt` e nella tabella dei tagli; «August/Augus Comte» → «Auguste Comte» nella tabella dei tagli.

## Cosa NON è stato verificato (o ha limiti)
- **Voci Kore:** non le ho ascoltate. Trascrizione e confronto fatti dalla master (`controllo_voci.json`); io ho letto solo la trascrizione di RIPASSO_FINALE, A0 e COMPITI.
- **Webcam:** il video sorgente è 1092×614, il docente occupa ~246×138 px; il 4:3 è ingrandito e un po' morbido. Limite della sorgente.
- **Sincronismo labbra/voce:** garantito per costruzione (audio e video dallo stesso file), **non misurato** con strumenti.
- **Controllo rapido:** `tesseract` non è installabile qui; ho messo al suo posto un lettore di testo (RapidOCR) con la stessa chiamata. Il risultato del controllo (piè di pagina, titolo) dipende da quello.
- **Foglio dei fotogrammi:** 24 fotogrammi: non si vedono tutte le schede (verifica, sigla finale, compiti 1, 3, 4). Sono state viste solo la scheda del compito 2 e quelle del glossario.
- **Card sole oltre 60 s e coerenza card/voce (10 punti):** i tempi delle card sono scelti da me dalla trascrizione; non ho fatto il controllo sui 10 punti con strumenti. Difetti non bloccanti possibili.
- **Sottotitoli:** trascrizione automatica con correzione dei nomi; possono restare piccoli errori. Fatti sul video finale.
- Immagini esterne: nessuna usata. Le slide sono ridisegnate dal materiale del docente; la sua registrazione è usata solo per la voce e il riquadro.
- Durata 53,0 min, nei limiti (50–60), una sola Parte.
- **Controllo separato (§11):** vedi sotto.
- **Controllo separato (§11)**, eseguito da un agente distinto, leggero (foglio, json, sha256, PDF, vtt, quiz): ha trovato 3 refusi (corretti sopra) e nessun altro difetto; sha256 e pesi OK (377 MB in totale). Limiti dichiarati dall'agente: il foglio ha solo 24 fotogrammi, quindi mappe, approfondimenti e schede di titolo non si vedono tutti (nel video ci sono: 5 mappe per argomento + mappa finale, 6 approfondimenti, titoli da 4 s; la timeline li mette dentro i pezzi vicini, non come voci a parte); non ha rivisto video, audio, sigla finale, pronuncia. Le risposte giuste sono sempre la prima nei json: l'ordine va mescolato dal player.
