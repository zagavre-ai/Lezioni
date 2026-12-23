# Rapporto di revisione · Scienza e cultura dell'alimentazione · «Macronutrienti» · Parte 1 (unica)

Tag: `alb-alimentazione-III-IV-lez10` · docente: Prof.ssa Piera Caputi · modello «Gonna».

## 1. Misure sul video finale (`Scienza_alimentazione_Lez10_Parte1_1080p.mp4`)
- Durata 66:59 (4019,35 s) · 1920×1080 · 30 fps · 120 579 fotogrammi (durata×30 = 120 580,5: scarto 1,5 fotogrammi) · 228,8 MB · x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica finale (i pezzi intermedi sono a CRF 16).
- Volume −16,3 LUFS, picco −1,0 dBTP (ricondotto con `volume16.py`: il parlato originale della prof ha picchi a +3 dBFS, già saturato alla registrazione).
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina letto). L'OCR del controllo è stato fatto con un sostituto di `tesseract` (rapidocr), perché `tesseract` non è installato nel contenitore. Foglio dei fotogrammi guardato a occhio: card intere e senza sovrapposizioni, schede blu a tutto schermo, tondo con fascia gialla, mappe con legenda, piè di pagina «materia · Pagina N».
- Scatto del jingle quiz (`controllo_jingle.py`, Q1–Q3): scarti +0,030 / +0,025 / +0,032 s, tutti entro la tolleranza del controllo (0,05 s); **non sono 0,0 s**.
- Timbro della voce della prof (energia sopra 4 kHz rispetto a sopra 100 Hz): originale −9,0 dB; pezzi finali D1a −11,1 · D1b −10,7 · D2a −10,6 · D2b −11,1 · D3a −10,3 · D3b −10,6 dB (limite −9…−20): **OK**.
- Pause mute oltre 2,5 s: 0 (silencedetect −45 dB). Sulle schede senza voce (quiz, tenuta delle mappe) c'è un leggero fondo sonoro sintetico.

## 2. Struttura
Sigla materia (15 s) → copertina (voce di benvenuto, nessun riquadro docente) → per ogni argomento: titolo con jingle, prof (due pezzi) con approfondimento animato Kore in mezzo, mappa costruita ramo per ramo, pillola con jingle `repaso`, quiz da 5 domande (jingle `quiz` a +0,5 s) → glossario, ripasso finale (3 voci), mappa finale (nutrienti), verifica di sbarramento (8 domande del test Excel, soglia 80%), sigla finale con avviso diritti, intro «Compiti» con jingle, compiti letti dalla voce Kore uno alla volta.
- **Durata 67 minuti: supera di 2 minuti il «circa 65».** Ho tenuto una sola Parte. Se la master preferisce dividere, il punto naturale è la fine dell'argomento 2 (minuto ~41); servirebbe lo spiegone della Parte 1.
- La prof introduce per circa 7 minuti prima della scheda del primo argomento (pezzo A1a: introduzione e prime diapositive); la copertina ha solo la voce Kore di benvenuto. Taglio da confermare a Sara.

## 3. Pezzi della prof (tagli solo sulla pausa, mai a metà frase)
Tabella inizio/fine di ogni pezzo (minuti sul video finale): vedi `tabella_pezzi.md`. Tutti e 6 i pezzi finiscono su frase finita (controllato sulla trascrizione). Pause oltre 1,2 s tra due frasi accorciate a 0,6 s: 29 tagli, 29,4 s in tutto. Nessun altro taglio nelle parole della prof. **Le proposte di taglio sono di Sara: non ne ho fatte altre.**

## 4. Refusi corretti nelle nostre slide/card (il file originale non è toccato)
perchè→perché, poichè→poiché, aminoacidi→amminoacidi, glicolipi→glicolipidi, «alcol ripo glicerolo»→«alcol tipo glicerolo», «o,5»→«0,5», spazi doppi, «digerente.Studi»; intervalli di percentuali con il trattino perso nell'estrazione dal PDF (4 8% → 4–8%, 0,5 2% → 0,5–2%, 20 25% → 20–25%, 10 15% → 10–15%); iniziale maiuscola nelle card che iniziavano in minuscolo (es. «mannosio: …»). Nel test: «Nessua»→«Nessuna», «intesino»→«intestino», «origie»→«origine»; nel quiz della prof «Grassi di origie animale» corretto. Sigle spiegate sullo schermo e a voce (IG, AAE, VB, HDL, LDL, kcal, pH, RNA, DNA…). **Le espansioni di LARN («Livelli di Assunzione di Riferimento di Nutrienti ed energia»), RNA, DNA, kcal e pH sono mie, non sono nel materiale: da ricontrollare.** Per OMS ho usato «Organizzazione Mondiale della Sanità», come nelle voci.

## 5. Anomalie nel materiale della prof (riportate come le dice lei, non toccate)
1. Titolo PDF «Scienze e cultura dell'alimentazione» (plurale); io uso «Scienza e cultura dell'alimentazione» come da prompt: **master da confermare**.
2. «cellobioso» nel testo e «cellobiosio» nella figura.
3. «decapeptide» nelle soglie peptide/proteina.
4. «proprietà coniugate» invece di «proteine coniugate».
5. «monogliceridi e digliceridi formati da 1 o 3 molecole» (dovrebbe essere 1 o 2).
6. Fabbisogno proteico: 1 g/kg (diapositiva 12) contro 0,9 g/kg (LARN, diapositiva sul fabbisogno).
7. Grassi: 30% / 20–25% / 20–30% / 35% in punti diversi.
8. A voce dice «due terzi animali» e poi corregge «due terzi vegetali».
9. Nomi di omega-3 e omega-6 detti in modo confuso.
10. «Lecitina ripo» (probabile «tipo»).
11. Diapositive 3 e 21 (tabelle del contenuto glucidico e degli effetti di carenza/eccesso di proteine) non sono commentate a voce: non compaiono nel video.
12. Mappe della prof senza la domanda come titolo: scritta da me con parole sue («Come si dividono i nutrienti?», «Come si classificano i glucidi?», «Come sono strutturati i protidi?», «Come si classificano i lipidi?»). La mappa dei glucidi ha il ramo «Concetti chiave» spostato dall'angolo alto a destra al livello degli altri figli (scelta di impaginazione).
13. Frasi delle diapositive scartate perché la prof non le dice (punteggio di allineamento troppo basso): circa 16 su 226; in particolare «Tra gli omopolisaccaridi abbiamo:» e «Il valore biologico delle proteine permette di stabilire…» (elenco completo in `dropped_*.json` nel lavoro, a richiesta).

## 6. Controllo separato di figure e mappe (agente diverso da chi ha montato)
Fatto un confronto visivo, a gruppi, tra originali e ridisegni (14 figure, 4 mappe). **Testi, numeri, sigle e valori delle tabelle identici all'originale.**
- Difetto trovato e **corretto**: nelle mappe dei protidi e dei lipidi i due rami in alto non erano collegati alla radice (anse isolate). Corretto e rigenerato il video delle due mappe; verificato a occhio sullo stato finale.
- Residui (non corretti, nel video consegnato): F1 (schema glucidi) etichette «si classificano in» e «che comprendono i» toccate da connettori; F11 (lipidi) «(sfingomieline)» tocca il bordo del riquadro e il riquadro Glicolipidi è vicino al bordo; F9 riquadri «globulari»/«fibrose» senza spazio; F12 mancano le due foto dell'originale (scatola di sardine, girasole); F13 colonna carenza alta con vuoto sotto. Gravità media o bassa.
- Nelle pagine con figura, le card più alte di 135 px sono state nascoste per non coprire la figura (la frase della prof resta nel parlato): pagine 9, 22, 26, 37, 48, 60, 61, 73, 84, 91, 105, 106; alcune pagine con figura restano quindi senza card per qualche decina di secondi (sempre sotto 70 s).
- **Non verificato:** confronto a 4× con le tolleranze (rette 1,5 px, curve 2 px) per F2, F6, F3 e per le frecce; stati intermedi dell'animazione delle mappe; pagina 56 (3 card molto lunghe) ha il testo ridotto a ~34 px per entrare nello schermo.

## 7. Voci Kore
18 voci della master controllate sul `controllo_voci.json` (somiglianza 0,84–1,0; bordi 0,0). Le differenze sono quasi tutte cifre scritte in numeri dal trascrittore. **Da riascoltare a orecchio, io non ho potuto:** COMPITI (0,857; la trascrizione sente «metaparia» al posto di «metabolismo» nel primo compito) e RIPASSO3 (0,842; solo cifre). In MAPPA_LIPIDI la trascrizione sente «lo por fegato» e «age» invece di «lo porta al fegato» e «AGE»; anche questo va ascoltato. Nessuna voce rigenerata. Ogni voce è normalizzata a −16 LUFS e ha dissolvenza di 30 ms. Nessuna voce dice il nome della docente.

## 8. Quiz
15 domande proposte da me (5 per argomento, 3 risposte, ordine delle risposte mescolato): **in attesa di approvazione della master**. Verifica: le 8 domande del test Excel con tutte le 6 risposte, soglia 80%; ho corretto i refusi (§4) e aggiunto le espansioni di OMS e LARN nel testo delle domande 5 e 7.

## 9. Compiti
`compiti.json` con le 5 domande del PDF della prof, parola per parola. Sullo schermo compaiono uno alla volta con il bordo giallo; la voce Kore è una sola (COMPITI) e i tempi sono quelli della sua trascrizione. In fondo la riga «Svolgi i compiti qui sotto e premi Consegna».

## 10. Dispensa e mappe
- `…_dispensa.pdf`: A4 orizzontale, 133 pagine, immagini prese dal video finale a tutta larghezza, strato di testo invisibile; copertina identica alla copertina del video (solo materia e titolo), nessun nome della docente. Ogni pagina mostra il fotogramma «a fine pagina»: le card in sequenza sono quelle accese nel video in quel momento.
- `…_MAPPE.pdf`: copertina con «MAPPE», poi le 4 mappe in A4 orizzontale a 1,5× con testo invisibile.

## 11. Cosa NON è stato verificato
- Sincronia labbra/voce misurata in numeri (scarto 0,04 s): l'audio e il tondo escono dagli stessi intervalli della registrazione, ma non ho misurato.
- Ascolto delle voci con nomi stranieri e di tutte le voci a orecchio.
- `controllo_finale.py` completo (troppo lento: non finito, quindi non lo conto come OK).
- Controllo «al millesimo» delle figure e delle mappe a 4× (§6).
- Immagini della prof nelle diapositive: usate quelle del suo file (la maggior parte ≤ 874 px, alcune a bassa risoluzione) senza miglioramento; le figure vettoriali sono sostitutive.
- Fonte immagini aggiunte: nessuna immagine presa dal web; solo 4 acquerelli generati dalla master (copertina e tre argomenti, 1376×768).
- Sottotitoli `.vtt`: per la prof dalla trascrizione originale mappata sul montaggio (refusi tecnici corretti a mano per pochi termini), per le voci Kore dai testi; non riascoltati.

## 12. File consegnati
Video a pezzi da 90 MB + `.sha256`, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (rigenerati sul video finale), `compiti.json`, `quiz_argomenti.json`, `verifica_sbarramento.json`, foglio dei fotogrammi e json del controllo rapido, dispensa, PDF delle mappe, `tabella_pezzi.md`.
