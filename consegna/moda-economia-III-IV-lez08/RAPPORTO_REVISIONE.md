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
