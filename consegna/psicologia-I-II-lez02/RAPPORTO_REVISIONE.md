# Rapporto di revisione · Psicologia · «La psicologia: nascita e sviluppi»

Due Parti: Parte 1 (argomenti 1–6, 53,6 min, 340 MB) e Parte 2 (spiegone + argomenti 7–10, 31,5 min, 186 MB). Parte 2 sotto i 50 min: il materiale del docente non basta per di più, non si è allungato.

## Misurato (controllo_rapido.py, ESITO OK su entrambe)
- 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz, una sola codifica, sotto i 400 MB.
- Volume −16,0 / −16,1 LUFS; picco −1,7 / −1,2 dBTP.
- Nessuna pausa muta oltre 2,5 s; nessuna schermata uguale oltre 3 minuti; titolo esatto in copertina.
- Foglio dei fotogrammi guardato (Parte 2 dopo la correzione del glossario).
- Tagli del docente: tabella_tagli.md, tutte le fini su frase finita.
- Sigla Psicologia 15 s (dal ramo scambio-mazzotti) in apertura.

## DIFETTI NOTI, NON RISOLTI (voci Kore)
Dal controllo_voci.json della master:
- **A4, A6, A7**: il testo di istruzione («dizione italiana cristallina, timbro luminoso…») è letto a voce; A6 ripete la prima frase; A7 dice un anno sbagliato (deve essere millenovecentotredici). **Sono bloccanti.** Chiesta la rigenerazione A4_R2, A6_R2, A7_R2 alla master. Alla loro arrivo si rimontano solo A4, A6, A7 (e PL se serve) e si riconsegna.
- **MAP4**: nomi (Gall, Broca, Donders, Wundt) da riascoltare.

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
- Nessun compito del docente nel materiale: niente intro «Compiti» né compiti.json.
- 6 card aggiunte (frasi vere del docente) per spezzare schermate lunghe; non sono nella dispensa. Refusi di trascrizione corretti: «Operaz» → «Operazioni».
- Dalla slide di Piaget: età riportate come le dice il docente (operatorio concreto «dagli 11 anni circa» e astratto 11–15): da ricontrollare.
- Quiz: 10×5 (quiz_argomenti.json), verifica di sbarramento 10 domande dal test Excel (verifica_finale.json), soglia 80%.
- Dispensa A4 (78 pagine, con testo invisibile), mappe.pdf con copertina «MAPPE».
- Video a pezzi da 90 MB: ricomporre con `cat file.mp4.parte_* > file.mp4` e verificare con il .sha256.
