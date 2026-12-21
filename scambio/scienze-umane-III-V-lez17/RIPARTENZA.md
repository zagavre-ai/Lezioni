# Lezione 17 Scienze umane · stato al 20/12 ore 23:00
Fatto: trascrizione, tagli del prof (T1-T5 + intro, con 0,5 s di silenzio ai bordi), slide a card (slides_def.py, gen_slides.py), mappe del prof ridisegnate (mappe.py), animazioni, schede blu, quiz (5x5), verifica (xlsx del prof), compiti.json, montaggio completo con voci SEGNAPOSTO (run_all.py, assemble.py).
Manca: voci Kore (testi_voci.json su voci-<tag>) -> copiare i wav in /home/user/w/vox/NOME.wav, trascriverli (trascrivi.py -> NOME.json), `python3 run_all.py ALL`, `python3 assemble.py`.
Da sistemare dopo le voci: picco -1 dBTP (usare loudnorm finale), controllo_rapido, dispensa.py, sottotitoli, timeline/scheda, RAPPORTO.
Nota materiale: MAPPE LEZIONE 17.pdf pagine 1-2 sono di altre lezioni (industria culturale, società di massa).

## 21/12 mattina
Voci arrivate tranne COPERTINA. Montaggio con voci vere fatto (39,9 min). controllo_rapido: unico errore = pausa muta sulla copertina (segnaposto). Mappe: jingle sul fermo di 4 s per non avere pause mute >2,5 s.
Quando arriva COPERTINA: copiare in /home/user/w/vox, `python3 run_all.py COVER`, `python3 assemble.py`, controllo_rapido, dispensa.py, sub_finale.py, scheda_da_timeline.py, RAPPORTO, consegna.
Voci da far riascoltare alla master: «Bauman» (R5, A5, COMPITI: trascritto Sigmund Baumann), «reshoring/friendshoring» (R5), «glocalizzazione» (GLOSSARIO trascritta «globalizzazione»). Approfondimenti A2/A3 più lunghi di 60 s (71 s e 78 s).
