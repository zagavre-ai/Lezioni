# RAPPORTO REVISIONE · Storia dell'arte V · «Oltre l'Impressionismo» (tag storia-arte-V-lez05)

**STATO (14/12): consegna completa tranne UNA voce.** Voci Kore montate: 20 su 21, PILL_3 compresa (rifatta dalla master). **PILL_6 (Rodin e Rosso) resta provvisoria (espeak)**: il file Kore in vox/ è ancora quello del 13/12, che dura 35 s e ripete le prime frasi («Rodin rompe… Medardo rosso porta nella scultura accademica. Dà ai corpi…» due volte), quindi non l'ho montato; serve una nuova PILL_6. Opere: nessuna opera Commons; come da master uso le immagini del docente migliorate (non alta risoluzione). Quiz dal materiale del docente approvati dalla master.

## Struttura (due Parti)
- Parte 1 (55,8 min): sigla, copertina + benvenuto, intro del docente (max 3 min), argomenti 1–4 (titolo+jingle, docente 4:3 con fascia gialla, approfondimento, pillola, quiz da 5).
- Parte 2 (18,1 min): sigla, spiegone della Parte 1, argomenti 5–6, glossario, ripasso finale, mappa finale, verifica di sbarramento (10 domande dal test Excel), sigla finale con diritti, «Compiti» (4 compiti esatti del docente, voce COMPITI). Parte 2 sotto i 50 min: la lezione ha poco materiale, non si allunga.
- Verifica e compiti solo in fondo alla Parte 2. `compiti.json`, `quiz_argomenti.json`, `verifica_finale.json` inclusi.

## Misure (video finali)
| | Parte 1 | Parte 2 |
|---|---|---|
| formato | 1920×1080, 30 fps | idem |
| durata | 56,12 min | 18,74 min |
| LUFS | −16,0 | −16,0 |
| peso | 372 MB (video con tetto 700 kbps: a CRF 19 puro pesava 746 MB) | 117 MB |
| controllo_rapido | ESITO OK, nessun errore, nessuna pausa muta, nessuna schermata ferma >3 min | ESITO OK |
Consegna a pezzi da 90 MB (`.partNN`) + `SHA256_video.txt` (concatenare i pezzi in ordine).
Foglio fotogrammi guardato per entrambe le Parti. Tabella dei tagli del docente: `tabella_tagli_P1.md`, `tabella_tagli_P2.md` (nessun taglio: nessuna pausa >2,13 s).

## Difetti noti / residui (da guardare)
1. **1 voce provvisoria** (PILL_6). Le 20 Kore montate hanno bordo finale 0,0 e somiglianza ASR 0,8–1,0 secondo la scheda della master (QUIZ_INTRO 0,8, PILL_1 0,87, COMPITI 0,87). La trascrizione ASR dei nomi stranieri è sporca (es. «Osman», «Sorat»): **non ho ascoltato la pronuncia dei nomi stranieri, la master controlli**.
2. **Immagini del docente migliorate, non alta risoluzione** (ritagli dalle slide, ≤1070 px, ingranditi 2–4×; nessuna opera Commons disponibile, decisione della master del 12/12). Chiavi: beraud, eiffel, cartolina, bagno, jatte, circo, signac, visione, cristo, davenire, patate, camera, notte, grano, giocatori, impiccato, sainte, bagnanti, pensatore, autoritratti, bookmaker, ecce_puer.
3. **Webcam**: sorgente 245×137 px, ritaglio 4:3 (183×137) ingrandito a 412×309 (Lanczos+nitidezza). La posizione del riquadro cambia per slide: scansione rifatta (scan3). Nell'ultimo foglio dei fotogrammi della Parte 1 il riquadro è pieno in tutti i 24 fotogrammi campionati; non ho verificato ogni secondo.
4. Introduzione animata/copertina senza riquadro del docente. Nel resto il docente è sempre in movimento (nessun fermo immagine).
5. Sottotitoli `.vtt`: da ASR (Parakeet) con correzioni regex dei nomi; **non riletti parola per parola**. Alcune frasi finali del docente (es. D6 «…di uno sguardo. infantile.») restano come trascritte.
6. Mappa del docente: una sola mappa (POST IMPRESSIONISMO), usata come mappa finale in Parte 2 (non una per argomento: il docente non ne ha fatte per argomento). Il titolo non era una domanda: scritto «Che cos'è il Post-Impressionismo?» con parole sue. Refuso «Cèzanne» → «Cézanne». Ridisegnata in vettoriale-HTML, colori BES, legenda, scritte ≥34 px. **Frecce S?a→S?b (da Pittore a seconda caratteristica) omesse per mancanza di spazio**; le altre frecce ci sono. Costruzione ramo per ramo con la voce.
7. Anomalie del materiale: il docente dice Ecce puer «1906», la sua didascalia 1905 → nessun anno nei nostri testi. Ritratto di Signac «Félix Fénéon, 1890» identificato da me: la master controlli. Non tutte le card del Seurat/Gauguin riprendono la slide: alcune sono frasi del docente per coprire tratti lunghi.
8. Caratteri: tutto Figtree/Bricolage; nessun numero di lezione; nessun nome del docente fuori dalla fascia gialla.

## NON verificato
- Timbro della voce del docente (>4 kHz vs >100 Hz) rispetto all'originale: **non misurato**. Catena: highpass 80 Hz, afftdn nr 6, compressore leggero, loudnorm −16.
- Sincronia labbra-voce (≤0,04 s): non misurata (clip tagliate sui campioni del sorgente, nessun ricampionamento a tempo).
- `controllo_jingle.py` (scatto quiz a 0,0 s): non lanciato.
- Controllo di un agente separato: non fatto (solo foglio + json guardati da me).
- Voci Kore: trascrizione e bordi da scheda della master; pronuncia dei nomi stranieri non ascoltata.
- Dispensa A4 (`StoriaArte_Lez5_Parte1/2_dispensa_A4.pdf`) e `StoriaArte_Lez5_mappe_A4.pdf` generate dai PNG; **strato di testo invisibile non verificato**.

## Tempi
Presa alle 12:08, consegna oltre le 2 h 30 (rifacimento webcam e mappa a metà lavoro). Segnalato alla master.

## Correzioni 28/12
- **P1 audio (BLOCCANTE al limite, picco −0,5 dBTP):** non confermato. Misurato sul file originale 1080p della Parte 1 (pezzi ricomposti, sha256 uguale a `SHA256_video.txt`) con ffmpeg ebur128 true-peak: −16,0 LUFS, picco −1,3 dBTP, entro il limite di −1 dBTP. Il −0,5 veniva dal Vimeo 720p ricodificato. Nessuna modifica al video né all'audio.
- Non verificato: altri punti dell'esito A (solo le migliorie, non toccate).
