# Rapporto di revisione · Economia e marketing delle aziende della moda · «Marketing online» (Parte 1 di 1)

Tag: moda-economia-III-IV-lez08 · Prof.ssa Piera Caputi · modello «Gonna» con la grafica di oggi.
File: `Economia_Lez8_Parte1_1080p.mp4` a pezzi da 90 MB (`.parte_00`–`.parte_03`) con `.sha256` (si ricompone con `cat`, controllato).

## Misure
- Durata 58 min 32,7 s (una sola Parte), 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, 297 MB.
- Volume −16,5 LUFS (soglia ±1), picco vero −2,7 dBTP (limitatore leggero: il primo mix usciva a +1,9 dBTP).
- Timbro del docente: acuti >4 kHz meno >100 Hz = −8,7 dB sull'originale e −8,7 dB dopo la pulizia (filtro 80 Hz + riduzione leggera): non alterato. Sul mix finale intero (con voci Kore e jingle) −10,8 dB. Nota: l'originale è già appena fuori dalla fascia −9/−20, ma la pulizia non lo cambia.
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma >3 min, titolo copertina 2/2 parole). Foglio dei fotogrammi e json in consegna.
- `controllo_jingle.py`: scatto del quiz a +0,003 s su tutti e 7 i quiz (OK).
- Fotogrammi = durata × 30 per ogni pezzo (frames dal montaggio); timeline e scheda rifatte sul video finale.
- Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra due frasi (una o due per pezzo); tabella dei tagli (inizio, fine, ultime parole, frase intera sì) in `tabella_tagli.md`: **tutti e 13 i pezzi finiscono su frase intera**.

## Struttura
Sigla (15 s) · copertina con benvenuto Kore e 7 argomenti · per ogni argomento: titolo con jingle, prof nel tondo ripulito con slide a card intere (max 3), approfondimento «Lo sapevi?» con acquerello (arg. 1–7; arg. 6 anche «Instagram in numeri»), mappa costruita ramo per ramo, pillola di ripasso, quiz da 5 domande · glossario (12 voci, 2 schermate) · ripasso finale · mappa finale · verifica di sbarramento (5 domande del test Excel) · sigla finale con avviso diritti · intro «Compiti» con jingle · 5 compiti letti dalla voce Kore. Dopo ogni parte tecnica rientra la prof con «Ora torniamo dalla professoressa».
Dispensa A4 orizzontale (91 pagine, stesse schermate del video, con strato di testo invisibile) e PDF delle mappe con copertina «MAPPE».

## Cosa NON è stato verificato (onestamente)
- Sincronia labbra/voce: costruita da un'unica lista di intervalli applicata a video e audio (scarto nullo per costruzione), **non misurata** a parte.
- Pronuncia delle voci Kore: controllo solo sulla trascrizione automatica (somiglianza media >0,95); non ascoltate. Trascrizioni deboli per nomi stranieri: B6 0,80, R7, A7 0,89, M7 0,92.
- Sottotitoli `.vtt`: tempi dei tratti della prof dalla trascrizione, tempi delle voci Kore **proporzionali** (non parola per parola).
- Copertina della dispensa e del PDF mappe: disegnata a parte in blu scuro (stessi caratteri e colori), **non è la copertina animata identica** alle slide.
- Immagini degli approfondimenti: 1376×768 come consegnate dalla master (non ingrandite). Nessuna immagine presa da Wikimedia: nessuna fonte esterna.
- Controllo dell'agente separato: vedi in fondo.

## Voce R7 (da rigenerare)
La voce consegnata `L8_R7.wav` (47 s) conteneva frasi non nel testo («Brillante, chiara, coinvolgente…») e il ripasso ripetuto due volte. Ho usato **solo la seconda metà** (dal secondo «Ricapitoliamo», tagliata in un silenzio). Segnalata alla master: se rigenera la voce, basta rifare R7 e rimontare.

## Anomalie nel materiale della prof (riportate come le dice lei)
- PDF: parola inglese «perceived» nel testo italiano.
- A voce: «blogmaker», «Barberi» (Burberry), «Hermesso» (Hermès); nomi delle blogger con varianti (Julie Sariñana, Aimee Song / «Amy Song» a voce): nei sottotitoli e nelle grafiche corretti come nel PDF.
- 24:29 lapsus «LinkedIn, come scusatemi, Twitter». 37:38 lapsus «gratitudine».
- Gucci «oltre 150.000» a voce, 154.000 nel PDF; Burberry «circa 500.000» a voce, 517.000 nel PDF: nelle grafiche i numeri sono quelli detti a voce.
- Nella sua mappa l'esempio Burberry sta sotto Facebook, a voce e nel PDF sotto Twitter: lasciato come nella mappa.
- La sua mappa usa «SEO»: spiegato «cioè sui motori di ricerca» a voce e sullo schermo.
- Il test Excel ha solo 5 domande e un refuso «definitivante» (corretto in «definitivamente» nella nostra grafica). Il compito 5 («web marketing») non è trattato in questa lezione.
- Le mappe del docente non hanno la domanda come titolo: scritte con le sue parole. La mappa «Principali piattaforme social» è unica nel suo file: per leggibilità (≥34 px) è divisa in due schermate (Facebook e Twitter; le altre piattaforme), stesse parole e stesse frecce. La mappa finale è una sintesi dei titoli delle sue mappe.
- Titolo del file dei compiti «Lezione 8: …»: nel json tolto il numero di lezione.

## Difetti trovati e corretti prima della consegna
- Mappa 6 con riquadri sovrapposti → layout a due file con frecce.
- Acquerelli non usati nella prima codifica (nome file sbagliato) → corretto e ricodificati i 19 pezzi coinvolti.
- Parola chiave troppo lunga («Ads: annunci a pagamento») che andava a capo → «Facebook Ads».
- Picco audio sopra −1 dBTP → limitatore.
- `controllo_rapido.py` richiede `tesseract` (installato); `controllo_jingle.py` ha un percorso fisso a un file inesistente: usato lo stesso controllo con `kit/suoni/quiz.wav`.

## Tagli proposti a Sara (non eseguiti)
Nessun taglio oltre le pause. Possibili, se Sara li vuole: le esitazioni «ehm/cioè» ripetute e i lapsus del 24:29 e 37:38 (taglio tra frasi, da decidere).

## Tempi
Consegna oltre le 2 ore e mezza previste: rendering lungo per attesa di voci e acquerelli (arrivati il 16 e 17/12).

## Controllo dell'agente separato (sul foglio, i json e la tabella; non ha rivisto il video)
Nessun difetto bloccante. Confermati: ESITO OK, piè di pagina, nome solo nella fascia gialla, schede blu scuro, card intere, mappe con legenda, jingle ±0,003 s, 13 pezzi con frase intera.
Punti minori (residui, non corretti):
1. «I follower dei brand»: l'acquerello a destra sfiora l'etichetta «circa 500.000» della barra Burberry (difetto estetico, non copre il testo).
2. Mappa a 3 colonne: testo impostato a 34 px (minimo); sul foglio ridotto sembra più piccolo.
3. Riga P7bc della tabella: il punto prima di «anche» è della trascrizione automatica; la frase del pezzo finisce davvero su «fidelizzazione.».
Non verificato dall'agente: sigla, copertina, spiegone, glossario, ripasso finale, sigla finale e compiti (il foglio ha solo 24 fotogrammi); timbro, sincronia, bordi delle voci. Il foglio non mostra le pause mute brevi: lo fa `controllo_rapido` (nessuna pausa oltre 2,5 s).
Parole straniere nelle parole chiave (follower, networking, target, storytelling, coupon): sono termini del materiale della prof.

## Correzioni 28/12 (video `_v2`, dispensa `_v2`)
Difetto segnalato dal controllo B2 (BLOCCANTE): ripasso finale «Tutta la lezione, argomento per argomento» (v1 55:57–56:54, ora 55:57–56:54, stessa durata) con 7 card di cui ne entravano 5: la sesta (YouTube, LinkedIn, Instagram, Pinterest e Snapchat) usciva dal fondo e copriva il piè di pagina, la settima (Hermès) non si vedeva.

**Fatto**
- Ripasso diviso in **due schermate**, nessuna parola tagliata o cambiata:
  - schermata 1 (da 55:57): card 1–5, identiche al v1 (fotogrammi originali, non toccati);
  - schermata 2 (da 56:37,6): card 6 e 7, titolo «Tutta la lezione, argomento per argomento» e piè di pagina «… · Pagina 87». Card intere di 38 px (stessa grafica: Figtree, bordo giallo, pallino, card attenuate), una sola frase per card, bordo giallo sulla card letta: card 6 dal 56:38,1 (la voce comincia la frase), card 7 dal 56:46,6 (stesso istante del v1).
  - Passaggio tra le due: dissolvenza di 0,7 s (56:37,25–56:37,95) dentro il silenzio della voce (la voce tace da 56:37,15 a 56:38,10). L'audio non è stato toccato.
- Piè di pagina delle pagine dopo il ripasso scalato di 1 (ora il ripasso occupa le pagine 86 e 87): mappa finale 88, verifica 89, intro «Compiti» 90, compiti 91. Ritoccate solo le cifre, anche durante le dissolvenze.
- **Dispensa** (`Dispensa_Lez8_Parte1_v2.pdf`, 92 pagine): la pagina del ripasso (pag. 87) è ora due pagine identiche alle due schermate del video (card 1–5 e card 6–7), con strato di testo invisibile; pagine seguenti con le stesse cifre del video.
- Timeline: `RF` (3357,033, 40,567 s) e `RF2` (3397,6, 16,266 s); scheda rigenerata col tool del kit sul video finale (durata 3512,7 s, argomenti e quiz identici al v1).
- Ricodificato solo il tratto da 56:30,4 (fotogramma chiave) alla fine (il resto del video è copiato senza ricodifica): x264 veryfast CRF 19, 1920×1080, 30 fps, **105381 fotogrammi = 3512,7 s × 30**, 298 MB.
- **Audio identico al v1 bit per bit** (stesso flusso AAC copiato: md5 uguale): parole del docente, voci Kore, jingle, volume e timbro invariati.

**Verificato** (su fotogrammi del video v2 e sui file consegnati)
- Fotogrammi guardati: dissolvenza 55:57→schermata 2, card 6 che entra, card 6/7 attive, fine ripasso e dissolvenza verso la mappa (la schermata 2 resta intera, nessuna card esce dal fondo, nessuna sovrapposizione con il piè di pagina), piè di pagina 87/88/89/90/91 sui fotogrammi delle schede interessate e sul foglio (ultimo fotogramma «Verifica finale … Pagina 89»).
- Concatenazione dei pezzi da 90 MB = file intero (sha256 uguale); `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo 2/2); foglio dei fotogrammi guardato.
- Dispensa: pagine 85–92 viste, cifre del piè di pagina controllate ingrandite, testo invisibile estratto con `pdftotext`.

**Da sapere / non verificato**
- Lo sfondo blu animato della schermata 2 non è l'originale (non c'è nel ramo): è **ricostruito** fotogramma per fotogramma dalle strisce libere dei fotogrammi del v1 (tono e movimento uguali, si vede solo che le due card sono su sfondo morbido). Dalla dissolvenza finale in poi lo sfondo resta fermo (circa 0,8 s) mentre sfuma nella mappa.
- Nel v1 gli ultimi 0,3 s del ripasso sfumavano al nero e poi tornavano chiari di colpo (scatto): nella schermata rifatta non c'è più (la dissolvenza verso la mappa parte dalla schermata chiara).
- Non aggiunto `trans.wav` tra le due schermate: è lo stesso pezzo (stessa voce continua), dissolvenza solo nel silenzio. Se la master lo vuole, basta mixarlo in 56:37,2.
- Tempi delle card 6 e 7: presi dal silenzio della voce e dai tempi del v1, **non** da una nuova trascrizione.
- `tesseract` non è installabile nella macchina: per `controllo_rapido.py` (OCR del piè di pagina e del titolo) ho usato un sostituto con lo stesso uscita (rapidocr-onnxruntime). Il resto del controllo è quello del kit.
- Non rifatti (audio identico): `controllo_jingle`, sincronia labbra, pronuncia delle voci, timbro. Non ascoltato il video. `.vtt` identico al v1 (stessi tempi), rinominato `_v2`. PDF delle mappe non toccato (non ho controllato se cita i numeri di pagina).
- Controllo dell'agente separato (§11) non eseguito su questa correzione.
- Strumenti usati: `correggi_rf.py`, `correggi_dispensa.py`, `ripasso_lib.py` (non nel repository; posso caricarli se servono).
