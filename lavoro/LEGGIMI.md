# Lavoro in corso · scienze-umane-III-V-lez10 (da rimuovere alla consegna)
Sorgenti del montaggio (Python: HTML+Playwright → PNG, ffmpeg), derivate dagli strumenti della lez01.
Rifacimento: video dalla release `scienze-umane-III-V-materiale` in /tmp/claude-0/w/video.mp4; `prof_clean.wav` = highpass 75 + afftdn nr=6 + loudnorm -16;
`dati/trasc.json` → /tmp/claude-0/w/trasc.json; `dati/sil.json` → /home/user/work/sil.json; voci Kore in build/vox/NOME.wav;
`cd build && python3 run10.py` (scene in out/), poi assemble.py, subs.py, pdfs10.py, tagli10.py.
Stato: montato con voci segnaposto (50,8 min). Mancano: voci Kore, codifica finale, controlli.
