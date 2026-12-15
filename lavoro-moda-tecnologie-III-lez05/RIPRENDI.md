# Ripresa del lavoro · moda-tecnologie-III-lez05 (stato 11/12 22:35)
Fatto: trascrizione (trasc.json), pause tra frasi (gaps.json), 63 slide (slides.py), 8 pezzi della prof (build_prof.py), titoli/quiz/fine (scenes.py), assemblaggio (assemble.py), sottotitoli (subs.py), dispensa (dispensa.py), quiz e verifica (quiz_argomenti.json, verifica_finale.json).
Aspetta dalla master: voci (vox/*.wav) e acquerelli (img/*.png) sul ramo voci-moda-tecnologie-III-lez05.
Per ripartire: scaricare la release moda-tecnologie-III-lez05 in lez05/, rifare prep.py e build_prof.py (env: pages.env), poi scenes.py BEN AN1.. R1.. Q1 GL RF VF, assemble.py.
Percorsi di lavoro: scratchpad .../lez05 (R) e .../lez05/build (B) nei file .py.

## Aggiornamento 12/12
Voci arrivate tranne QUIZ_INTRO, A1..A6_APPROF, RIP5 (master: domani). Montaggio provvisorio completo OK (52 min, -16,1 LUFS, picco -1,7, 93552 fotogrammi, timbro e sync misurati: misure.py).
Quando arrivano: `git pull` in wt_voci, poi `python3 scenes.py AN1 AN2 AN3 AN4 AN5 AN6 RF Q1` (in 3 processi), `python3 assemble.py`, `python3 misure.py`, controllo_rapido.py (serve tesseract: apt-get install tesseract-ocr), subs.py, dispensa.py, quiz/verifica/timeline/scheda, RAPPORTO, agente separato, consegna su revisione-.
Pause mute attese solo dove mancano le voci.

## 15/12 compiti
Aggiunti pezzi CI (intro Compiti) e CO (compiti + voce COMPITI) dopo SF. Quando arriva vox/COMPITI.wav: `python3 tempi_compiti.py`, `python3 scenes.py CO`, `python3 assemble.py`, misure, controllo_rapido, subs, timeline, scheda, split+sha, rapporto, riconsegna v3.
