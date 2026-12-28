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

## Correzioni 28/12 (v2) · risposte dei quiz e della verifica nel video
**Difetto BLOCCANTE (controllo C2): risposte mostrate nel video.** Verificato sul video v1: i tre quiz (da 5 domande, 61,2 s l'uno) mostravano a ogni domanda «✓ Risposta corretta: X» con la risposta giusta in verde (visti Q1 a 1408 s, Q3 a 3560 s…), e la verifica di sbarramento (8 domande, 121,2 s) evidenziava la risposta giusta in verde (visto a 3905 s, domanda 8). **Vero.**

**Cosa ho fatto** (modello: Cucina 5, dove quiz e verifica nel video sono una scheda breve e le domande le fa la pagina):
- Le 3 schede quiz (Q1, Q2, Q3) sono ora una scheda breve blu a tutto schermo, 9 s: «METTITI ALLA PROVA · Quiz · <argomento> · Cinque domande · Per continuare serve almeno l'80% di risposte giuste». Stesso fondo blu animato, stessa intestazione e piè di pagina («Scienza e cultura dell'alimentazione · Pagina N», N = pagina della prima domanda del v1: 40, 76, 110). Dissolvenze di ingresso e uscita agganciate ai fotogrammi originali (nessun salto).
- Audio delle schede: preso dal video v1 (stessi campioni): il jingle `quiz` resta a +0,5 s dall'inizio scheda come prima (scarto invariato rispetto a v1: +0,030/+0,025/+0,032 s misurati dalla chat; non rimisurato); il suono di «cambio domanda» a +9,1 s è tolto, uscita audio con dissolvenza di 0,3 s.
- Verifica di sbarramento: tenuta solo la scheda «Verifica di sbarramento» con la voce Kore («Rispondi alle otto domande. Per continuare serve almeno l'ottanta per cento…», 10,5 s, invariata). Tolte le 8 schede domanda con le risposte (121,2 s). Le 8 domande restano in `verifica_sbarramento.json` e le fa la pagina, che si ferma sulla scheda (come in Cucina 5, dove la verifica nel video è solo la scheda introduttiva).
- Il resto del video è identico al v1: i pezzi non toccati sono copiati senza ricodificare (copia dei pacchetti); sono ricodificate (x264 veryfast CRF 19, stessi parametri) solo 4 finestre di 2–20 s attorno ai tagli. Audio: ricostruito dal v1 con gli stessi campioni e ricodificato AAC 192k, con −0,3 dB per riportare il picco sotto −1 dBTP.

**Misure v2:** durata video 3741,53 s (112 246 fotogrammi = durata × 30, verificato con ffprobe); durata contenitore 3741,59 s (l'audio è 0,056 s più lungo, come nel v1). 1920×1080, 30 fps. Peso 215 MB. Volume −16,6 LUFS, picco −1,2 dBFS (ebur128). `silencedetect −45 dB / 2,5 s`: nessuna pausa. Fotogrammi dei passaggi (dissolvenze) controllati: nessun salto di luminosità (stessa curva del v1).

**Nuovi tempi (soste della pagina)** in `soste_alb-alimentazione-III-IV-lez10-p1.json`: Q1 1386,34 (invariato) · Q2 2402,45 (era 2454,65) · Q3 3451,78 (era 3556,18) · VF 3621,16 (era 3777,76). Ogni tempo = inizio scheda + 1,8 s, verificato con un fotogramma (cade sulla scheda quiz / sulla scheda «Verifica di sbarramento»). **Durata nuova Parte 1: 3741,59 s (62:22), prima 4019,35 s: la pagina (CFG.dur e soste) va aggiornata dalla master.**
`timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json` (rigenerata con `scheda_da_timeline.py` sul video v2) e `Scienza_alimentazione_Lez10_Parte1_1080p_v2.vtt` (cue spostati; nessun cue perso) sono aggiornati. Con 62 minuti la lezione sta ora sotto i 65: resta una sola Parte senza dover più dividere.

**Cosa NON ho fatto / non ho verificato**
- **Dispensa A4 e PDF delle mappe non toccati:** la dispensa (133 pagine) contiene ancora le pagine dei quiz con «Risposta corretta» (22 occorrenze) e la numerazione del v1. Non è un difetto segnalato dal controllo; da decidere con la master se rifarla uguale al video v2.
- Nel video v2 la numerazione «Pagina N» dopo i quiz salta (es. 40 → 45) perché le pagine delle domande tolte non ci sono più: non toccato (miglioria).
- La scheda breve a +1,8 s (sosta della pagina) mostra la prima riga; la seconda riga compare a +2,2 s.
- Non rifatti: sincronia labbra, giunzioni del docente, timbro (le parti della prof sono copiate dal v1 senza modifiche), pronuncia.
- Le migliorie (schermate con solo il tondo, scritte mappe ~30 px, ecc.) non sono state toccate.

**Controllo rapido sul v2: NON finito.** Ho installato `tesseract` e lanciato `controllo_rapido.py` sul v2, ma con la macchina a carico ~50 l'OCR dei piè di pagina non è arrivato in fondo (interrotto dopo ~50 minuti): non scrivo «OK». Nel ramo restano il foglio e il json del **v1** (`controllo_rapido_…1080p.json`, ESITO OK sul v1, ora superato). Per il v2 ho fatto a mano: `foglio_fotogrammi_Scienza_alimentazione_Lez10_Parte1_1080p_v2.jpg` (24 fotogrammi col minuto, guardato: schede quiz brevi, schede blu a tutto schermo, nessuna scheda bianca, verifica, sigla, compiti), `ebur128` (−16,6 LUFS, picco −1,2 dBFS), `silencedetect` (nessuna pausa oltre 2,5 s), conteggio fotogrammi/pacchetti e continuità dei timestamp. **Non completato:** decodifica integrale del file v2 per cercare errori (interrotta dal carico; i pezzi copiati dal v1 sono identici, i pezzi nuovi sono stati decodificati dai fotogrammi di controllo).
