#!/bin/bash
cd /home/claude/w/code
W=/home/claude/w;V=$W/out/Storia_III_Lez4_Parte1_1080p.mp4;mkdir -p $W/consegna
python3 subs.py $V $W/consegna/Storia_III_Lez4_Parte1.vtt > subs1.log 2>&1
python3 package.py > package.log 2>&1
O=$W/consegna/controlli_Parte1.txt;: > $O
echo "== controllo_finale" >> $O; python3 /home/user/Lezioni/kit/tools/controllo_finale.py $V $W/timeline_Parte1.json $W/consegna/Storia_III_Lez4_Parte1.vtt >> $O 2>&1
echo "== controllo_jingle" >> $O; python3 /home/user/Lezioni/kit/tools/controllo_jingle.py $V $W/timeline_Parte1.json >> $O 2>&1
echo "== timbro" >> $O; python3 timbro.py $V >> $O 2>&1
python3 /home/user/Lezioni/kit/tools/controllo_rapido.py $V "Mondi in trasformazione" $W/consegna > rapido1.log 2>&1
echo ok > $W/catena6.ok
