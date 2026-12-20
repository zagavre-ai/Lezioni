Stato 20/12 ~15:15: montaggio pronto con voci segnaposto, tutto in /home/user/work (effimero).
Per riprendere: scaricare dalla release scienze-umane-III-V-materiale video lezione 6 (asset 910412478) in work/mat/lez.mp4, copiare i .py in work/build, trascrizione in work/tr/lez.json,
mettere le voci Kore in work/vox/NOME.wav (da ramo voci-<tag>, cartella vox), cancellare i .ok di C,A*,M*,P*,G,R,MF,V,KC, poi: python3 assemble.py OUT.mp4 ; dispensa.py ; subs.py ; controllo_rapido.py
Per le voci reali serve trascrivi_vox.py (trascrizione delle voci Kore con sherpa, da scrivere: run(wav,out_json) -> [[t,parola],...]).
