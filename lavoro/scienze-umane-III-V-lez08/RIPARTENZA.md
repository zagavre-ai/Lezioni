# Ripartenza lezione scienze-umane-III-V-lez08 (se la macchina si chiude)
1. Scarica dalla release `scienze-umane-III-V-materiale` solo: LEZIONE.8 mp4 (asset 910578744), MAPPE (908421905), SLIDE (908422415), QUIZ (908422224), SCIENZE.UMANE (910301813). Estrai solo la lezione 8 in /home/user/lav/mat (video.mp4, ...).
2. Copia questa cartella in /home/user/lav/src. Audio: orig.wav = estratto 48k mono del video; prof.wav = highpass80 + afftdn nr8 + loudnorm -16 (vedi rapporto).
3. Voci Kore: scambio/<tag>/vox/*.wav dal ramo voci-<tag> in /home/user/lav/vox/.
4. `python3 final.py` (pezzi in out/), con FORCE=1 per rifare; poi `python3 assemble.py`, `python3 consegna.py`, `python3 dispensa.py`.
