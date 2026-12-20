# Ripartenza lez05 Scienze umane (stato 20/12 sera)
Fatto: pezzi del prof (INTRO, A1–A4) e tutte le animazioni con voci SEGNAPOSTO; quiz_argomenti.json, verifica_finale.json, compiti.json, dispensa e PDF mappe.
Mancano le voci Kore (testi in testi_voci.json, ramo voci-scienze-umane-III-V-lez05, cartella scambio/<tag>/vox/NOME.wav).
Per ripartire (macchina nuova): materiale dalla release scienze-umane-III-V-materiale (video LEZIONE.5 -> /home/user/work/lez5.mp4), pip install opencv-python-headless cairosvg; copiare lavoro_<tag>/*.py in /home/user/work/b; rifare trasc.json con kit/tools/trascrivi.py (gia' qui), a.npy, prof48.wav (highpass70, afftdn nr6, +16.3 dB, alimiter).
1. copiare vox/*.wav in /home/user/work/vox; 2. python3 lesson.py (ricostruisce tutti i pezzi con le voci vere, trascrive ogni voce); 3. python3 assemble.py video -> final.mp4; 4. controllo_rapido.py, sottotitoli, timeline, scheda, consegna.
Prof: INTRO/A1–A4 con build_prof_all.py/build_prof_34.py/build_prof_4.py (non dipendono dalle voci).
