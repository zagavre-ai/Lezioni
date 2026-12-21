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
