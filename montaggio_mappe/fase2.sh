#!/bin/bash
# Quando le 6 voci MAPPA_*.wav sono su origin/voci-moda-tecnologie-III-lez06. Dopo: guardare esiti_voci, fogli; poi consegna.py, commit senza firma, push.
set -e; S=/tmp/claude-0/s/556126774209/scratchpad; T=moda-tecnologie-III-lez06; export TELESIO_ASR=$S/asr OMP_THREAD_LIMIT=1
cd $S/wt_voci06; git fetch -q origin voci-$T; git checkout -q --detach FETCH_HEAD
for v in 1 2 3 4 SPIEG FIN; do test -s scambio/$T/vox/MAPPA_$v.wav; done
cd $S/wt_lez06/montaggio_mappe; O=$S/l6/finale
for p in 1 2; do python3 inserisci.py --vox $S/wt_voci06/scambio/$T/vox --video $S/l6 --out $O --parte $p; done
for n in Parte1_1080p_v2 Parte2_1080p_v3; do python3 -W ignore ../kit/tools/controllo_rapido.py $O/Tecnologie_Lez6_$n.mp4 "Nobilitazione" $O; done
echo "ORA: esiti_voci_Parte*.json e i due fogli; se tutto va bene: python3 consegna.py $O"
