# Lavoro in corso · scienze-umane-III-V-lez01 (da rimuovere alla consegna)
Sorgenti del montaggio (Python: HTML+Playwright → PNG, ffmpeg). Rifacimento: scaricare il video dalla release `scienze-umane-III-V-materiale`,
metterlo in /tmp/claude-0/w/video.mp4, estrarre audio pulito (`prof_clean.wav`: highpass 75 + afftdn nr=6), copiare `trasc_originale.json` come `/tmp/claude-0/w/trasc.json`,
voci Kore in `build/vox/NOME.wav`, poi `python3 run.py`, `assemble.py`, `subs.py`, `pdfs.py`.
Stato: montato con voci segnaposto (36,6 min). Mancano: voci Kore, sigla Scienze umane, codifica finale, controlli.
