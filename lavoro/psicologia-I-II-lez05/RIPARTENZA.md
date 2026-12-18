# Psicologia lez05 · ripartenza quando arrivano le voci
1. `git fetch origin voci-psicologia-I-II-lez05`; copia `scambio/psicologia-I-II-lez05/vox/*.wav` in `/home/user/w/vox/` (18 voci: BENVENUTO, ARGOMENTI, A1-A4, R1-R4, M1-M5, GLOSSARIO, RIEPILOGO, COMPITI). Ascolta/trascrivi ogni voce (voci.py lo fa) e controlla numeri e nomi stranieri.
2. Cancella i pezzi non-prof: `cd lav/pezzi && ls | grep -v -E '^(INTRO|PROF[1-4]|SIGLA|SIGLA_FIN)\.mp4$' | xargs rm`; i png con voci si rigenerano da soli.
3. `python3 finale.py` (1 worker: i pezzi del prof sono già pronti), poi `python3 post.py`, `python3 dispensa.py`, `controllo_rapido.py`, `scheda_da_timeline.py`, `controllo_jingle.py`.
4. Consegna su `revisione-psicologia-I-II-lez05` (video a pezzi da 90 MB + sha256, vtt, timeline, scheda, quiz, verifica, compiti.json, dispensa, mappe, foglio, json, RAPPORTO).
