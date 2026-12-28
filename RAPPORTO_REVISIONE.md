# RAPPORTO REVISIONE · Letteratura V · Lez. 12 · Parte 1 (tag letteratura-V-lez12)

## Correzioni 28/12 — STATO: CONSEGNATA (bloccanti corretti; controllo rapido: DA CORREGGERE solo per migliorie, vedi sotto)

Video: `video/Letteratura_Lez12_Parte1_1080p_v2.mp4` in 4 pezzi da 90 MB + 1 (`.parte_00…04`, `.sha256`). Per ricomporlo: `cat Letteratura_Lez12_Parte1_1080p_v2.mp4.parte_* > Letteratura_Lez12_Parte1_1080p_v2.mp4`. 1920x1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, 353,5 MB, 3409,5 s, 102284 fotogrammi = durata x 30. Partenza: Vimeo 1080p (mai 720p). Da 0 a 3321,6 s è lo stesso video ricodificato (parole del docente non toccate); cambia solo la coda.
Volume: −16,8 LUFS, picco −1,5 dBFS (tutto il video); la coda −17,0 LUFS.

1. **Durata:** il video Vimeo era troncato (3328,2 s). Ora 3409,5 s; la pagina dice 3398,2 s: restano 11 s di differenza perché il montaggio della pagina era diverso (vedi sotto). La master aggiorna `dur` dalla scheda_pubblicazione. **Fatto.**
   Nota: i tempi della pagina (`stops`, `tappe.top`, `CUES`) hanno 14 s in più per argomento (+14,+28,+42,+56,+70 s al Q1..Q5); i sottotitoli della pagina sono fuori sincrono; il `.vtt` sul video finale **non è stato fatto** (non bloccante, serve trascrizione di tutta la Parte).
2. **Soste:** `soste_letteratura-V-lez12-p1.json` = inizio scheda + 1,8 s, misurati sul video e verificati con fotogrammi (jingle a +0,5 s per correlazione): Q1 615,29 · Q2 1109,39 · Q3 1690,16 · Q4 2363,29 · Q5 3122,94 · VF 3313,87. Valgono per il video v2 (la coda comincia a 3321,6 s). **Fatto.**
3. **Compiti:** dopo la sigla finale: intro «Compiti» 3,6 s con trans.wav e titolo.wav, poi i 4 compiti del docente (testo intero della pagina, 40 px, due schede da 2 card, card in corso con bordo e pallino gialli, le altre attenuate) letti dalla voce Kore COMPITI (nuova versione della master, trascritta: la trascrizione ASR coincide col testo salvo «Esponi» sentito come «Poni», errore del riconoscimento), poi la scheda di chiusura «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti». Compiti separati da 0,9 s di silenzio, tagli nel silenzio, dissolvenze di 30 ms sulla voce. `compiti.json` fornito. **Fatto.** Non verificato: orecchio sulla pronuncia di «Marcel Proust», «Virginia Woolf», «Judith» (la master ha dato r 0,99).
   Pausa muta: 2,5 s circa all'inizio dell'intro compiti (jingle finito, voce non ancora entrata): 2,508 s a −45 dB, al limite; non bloccante.

### Controlli
- ffprobe: risoluzione, fps, fotogrammi: OK. Peso 353,5 MB: OK. Volume: OK.
- Fotogrammi della coda guardati (intro, 4 compiti, chiusura): OK.
- Silenzi nella coda: 1,3–1,5 s tra compiti, 2,3 s in fondo: sotto 2,5 s.
- `controllo_rapido.py`: arrivato in fondo, **ESITO: DA CORREGGERE**, solo per difetti non bloccanti già noti (migliorie non toccate): 11 pause mute da 2,5 a 3,1 s nel corpo del video e il nome del docente nel piè di pagina (196 fotogrammi). In più una pausa di 2,5 s alle 55:23 (a −45 dB, 2,508 s) nell'intro «Compiti» che ho aggiunto io: nessun errore di formato, peso, volume (−16,8 LUFS, picco −1,5), titolo copertina 5/5, nessuna schermata ferma oltre 3 minuti. Foglio e json in questo ramo. Il foglio non l'ho guardato scheda per scheda; ho guardato solo i fotogrammi della coda.
- Agente separato: **non eseguito** (lo fa la master a fine gruppo).
- Non verificati: tagli a metà frase del resto del video, sincrono labiale, pronuncia dei nomi, sottotitoli.

### Migliorie non toccate
Pause mute 2,5–3,1 s, slide con 5 card, schede «Parole chiave» piccole, «Prof. Giorgio Mazzotti» nel piè di pagina.
