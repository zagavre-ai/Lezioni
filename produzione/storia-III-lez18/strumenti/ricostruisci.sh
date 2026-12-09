#!/bin/bash
# Seconda parte: rifa' le schede con voce e tutto il resto (dopo aver letto check_voci.log)
set -x
cd /home/user/w/clips
rm -f p1_cop.mkv* p1_AP*.mkv* p1_pill*.mkv* p1_glos*.mkv* p1_ripf*.mkv* p1_compi*.mkv* p1_fine*.mkv* p1_verifica.mkv* j1_* part1*
rm -f ../slides/cop* ../slides/AP* ../slides/pill* ../slides/glos* ../slides/ripf* ../slides/compi* ../slides/fine* ../slides/verifica*
rm -f ../voc/*_p2.wav ../out/*.mp4 ../consegna/*_asr.* ../consegna/foglio* ../consegna/controllo_rapido* ../run1.done ../fin1.done ../rapido1.done
cd /home/user/w/code
python3 run_part.py > run1.log 2>&1
python3 finalize.py 1 > fin1.log 2>&1
python3 subs.py ../out/Storia_Lez18_Parte1_1080p.mp4 ../consegna/Storia_Lez18_Parte1.vtt > subs1.log 2>&1
python3 package.py > package.log 2>&1
python3 /home/user/Lezioni/kit/tools/controllo_rapido.py ../out/Storia_Lez18_Parte1_1080p.mp4 "Il Seicento" ../consegna > rapido1.log 2>&1
python3 sync_check.py > sync1.log 2>&1
python3 timbro.py ../mat/LEZIONE.18.IL.SEICENTO.mp4 ../out/Storia_Lez18_Parte1_1080p.mp4 > timbro1.log 2>&1
echo ok > ../catena.ok
