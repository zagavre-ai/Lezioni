# Rapporto di revisione · Psicologia · «La psicologia: nascita e sviluppi»

Due Parti: Parte 1 (argomenti 1–6, 53,0 min, 337 MB) e Parte 2 (spiegone + argomenti 7–10 + compiti, 32,8 min, 193 MB). Parte 2 sotto i 50 min: il materiale del docente non basta per di più, non si è allungato.

## Misurato (controllo_rapido.py, ESITO OK su entrambe)
- 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz, una sola codifica, sotto i 400 MB.
- Volume −16,0 / −16,1 LUFS; picco −1,2 / −1,9 dBTP.
- Nessuna pausa muta oltre 2,5 s; nessuna schermata uguale oltre 3 minuti; titolo esatto in copertina.
- Foglio dei fotogrammi guardato (Parte 2 dopo la correzione del glossario).
- Tagli del docente: tabella_tagli.md, tutte le fini su frase finita.
- Sigla Psicologia 15 s (dal ramo scambio-mazzotti) in apertura.

## Voci Kore: difetti trovati e corretti
- **A4, A6, A7** (confermato con una seconda trascrizione indipendente): il testo di istruzione («dizione italiana cristallina, timbro luminoso…») era letto a voce; in A4 e A6 la prima frase era ripetuta. La master non le ha rigenerate (file identici). **Le ho tagliate io** sul file Kore: tolto l'inizio (A4 da 17,2 s; A6 da 20,05 s; A7 da 16,05 s), con dissolvenza di 30 ms. Ritrascritte le prime frasi dopo il taglio: complete e corrette. **La master deve ascoltarle** (non ascoltate da me).
- A7: l'anno detto è «millenovecentotredici», corretto (era un falso allarme della trascrizione a pezzi).
- MAP4: nomi (Gall, Broca, Müller, Fechner, Donders, Wundt) corretti nella trascrizione.

## NON verificato
- Nessuna voce è stata ascoltata: solo la trascrizione della master e un controllo Gemini su S2.
- Sincronia labbra/voce (0,04 s) non misurata.
- Timbro (4–12 kHz contro sopra 100 Hz) non misurato; filtro leggero, loudnorm a due passate.
- Controllo da agente separato non fatto: l'ho fatto io, sul foglio e sul json.
- Bordo giallo delle card controllato solo a campione, tempi da silencedetect e interpolazione.
- Sottotitoli: .vtt fatto sul video finale con tabella di correzioni dei termini; non riletto per intero.

## Altro
- Immagini: solo slide e mappe del docente; nessuna immagine esterna.
- Mappe del docente ridisegnate in vettoriale, colori BES e legenda (mappe.pdf, 7 mappe).
- Compiti del docente (LEZIONE 2.pdf, 4 compiti): sigla finale, intro «Compiti» (3,5 s con jingle), scheda animata con voce COMPITI (parole esatte; ai tempi di ogni compito, bordo giallo), `compiti.json`. Unica aggiunta: «cioè Human Information Processing» dopo H.I.P. (sigla rispiegata). I compiti non sono nella dispensa.
- 6 card aggiunte (frasi vere del docente) per spezzare schermate lunghe; non sono nella dispensa. Refusi di trascrizione corretti: «Operaz» → «Operazioni».
- Dalla slide di Piaget: età riportate come le dice il docente (operatorio concreto «dagli 11 anni circa» e astratto 11–15): da ricontrollare.
- Quiz: 10×5 (quiz_argomenti.json), verifica di sbarramento 10 domande dal test Excel (verifica_finale.json), soglia 80%.
- Dispensa A4 (78 pagine, con testo invisibile), mappe.pdf con copertina «MAPPE».
- Video a pezzi da 90 MB: ricomporre con `cat file.mp4.parte_* > file.mp4` e verificare con il .sha256.

## Correzioni 28/12 (controllo A)
**Difetto BLOCCANTE [P2 0:20–1:30]: spiegone d'apertura della Parte 2, titoli e sottotitoli sovrapposti e illeggibili.**
- **Verificato vero**: nel v1 titolo e sottotitolo di ogni argomento restavano accesi e si sommavano uno sopra l'altro (fotogrammi 0:40, 0:45, 0:60, 1:30). In più la mappa a destra era sbagliata: la mappa «Quando nasce la psicologia…» restava ferma da 0:55 fino alla fine, anche mentre la voce parlava di Gage e delle scuole di pensiero.
- **Fatto**: rifatta SOLO la scena dello spiegone (fotogrammi 450–3193, 15,0–106,47 s). Strumento: `tools/spiegone_p2_fix.py`. Fondo animato, intestazione gialla, piè di pagina e voce Kore sono quelli originali; il testo sovrapposto è stato tolto dal fondo e ridisegnato **un argomento alla volta**, con dissolvenza (esce prima che entri il successivo, mai due titoli insieme). Titolo Bricolage Grotesque 800 a 70 px, sottotitolo Figtree 40 px, nessuna sovrapposizione col riquadro della mappa.
- **Tempi allineati alla voce Kore già esistente** (trascritta: la voce non è stata toccata): 15,0 «Che cos'è la mente» · 40,0 «Le origini filosofiche» · 50,9 «Il cervello e Phineas Gage» · 61,9 «La psicologia scientifica» · 77,0 «Le prime scuole di pensiero».
- **Mappe a destra allineate alla voce** (prese da `mappe.pdf`/dispensa, nitide, stessa grafica): «Che cos'è la psicologia?» (argomenti 1–2), «L'indagine scientifica sulla mente» (Gage), «Quando nasce la psicologia come disciplina scientifica?», «Le prime scuole di pensiero della psicologia». Per le «origini filosofiche» il docente non ha una mappa propria: resta la prima.
- **Testi nuovi dei sottotitoli, tutti dalle parole della voce**: «Psiche e logos · processi mentali»; «Platone e Aristotele · Cartesio · dualismo»; «Cervello, emozioni e personalità»; «Fechner · Donders · Wilhelm Wundt a Lipsia»; «Strutturalismo · Funzionalismo · Gestalt». Titoli e sottotitoli originali del v1 non erano leggibili: i testi sono una ricostruzione dal parlato, **da ricontrollare dalla master**.
- **Durata identica**: 58962 fotogrammi = 1965,433 s, prima e dopo; audio copiato senza ricodifica (md5 del flusso audio identico al v1); temporizzazione video/audio identica (start 0,021 s come nel v1). Timeline e scheda di pubblicazione invariate (copiati/rigenerati: scheda identica al v1), nessun `soste_` necessario. Nessun altro tratto del video toccato: i tratti prima e dopo la scena sono copiati dal v1 senza ricodifica (la scena è un taglio da chiave a chiave, 15,021 s e 106,488 s); la scena nuova è x264 veryfast CRF 19 con lo stesso SPS (profilo High, livello 4.0, tag colore bt470bg).
- **Consegna**: `Psicologia_Lez2_Parte2_1080p_v2.mp4` a pezzi da 90 MB + sha256 (il file intero, 204,8 MB, e i 3 pezzi); `.vtt` rinominato `_v2` (contenuto invariato: parole del docente e tempi non cambiano); `timeline_Parte2_v2.json`, `scheda_pubblicazione_Parte2_v2.json`. Tolti i pezzi del v1 della Parte 2 (Parte 1 e il suo v1 invariati).
- **Non toccato (migliorie, fuori dalla scena)**: pause mute sulle mappe, glossario con testo piccolo e «Psicologia dell'emergenza» che sfora (29:20).
- **Non verificato**: la voce Kore dello spiegone non è stata riascoltata (nessuna modifica all'audio); sul video finale ho guardato solo i fotogrammi di controllo della scena e il foglio del controllo rapido, non ogni fotogramma. La dissolvenza a nero di inizio/fine scena è rispettata (derivata dal piè di pagina originale). La mappa di «Le prime scuole di pensiero» del docente comprende anche comportamentismo e cognitivismo, che la voce introduce subito dopo: è la sua mappa per quell'argomento, lasciata com'è.
- **controllo_rapido.py sul v2 della Parte 2: ESITO OK** (`controllo_rapido_Psicologia_Lez2_Parte2_1080p_v2.json`; 1920×1080 30 fps, 195 MB, −16,1 LUFS, picco −1,9 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min). Foglio dei fotogrammi guardato: il fotogramma 0:40 mostra «Le origini filosofiche» + sottotitolo, un solo argomento, nessuna sovrapposizione. L'avviso «titolo non letto in copertina» riguarda la copertina, che nella Parte 2 non c'è (è nella Parte 1, invariata). Controllo di un agente separato non fatto.
