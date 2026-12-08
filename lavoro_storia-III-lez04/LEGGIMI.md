Stato del lavoro storia-III-lez04 (chat di produzione), per riprendere se il contenitore viene riciclato.
- Montaggio di prova completo con voci provvisorie: 60 clip, 59,4 min (una sola Parte). Mancano le voci Kore vere (ramo voci-storia-III-lez04, 73 voci).
- Percorsi usati dal codice: /home/claude/w (codice in w/code, trascrizione in w/asr/trasc_prof.json, immagini in w/img, compiti_prof.json, testi_voci.json, quiz.json in w/).
- Il riquadro 4:3 e l'audio si rifanno dal video del docente: crop=185:139:854:329 -> 412x309 (cam.mp4, yuv444p); audio highpass 80 Hz + afftdn nr=6.
- Poi: python3 prov.py (solo per le voci mancanti), python3 run_part.py 1, finalize.py 1, subs.py, controlli, package.py, controllo_rapido.py.
