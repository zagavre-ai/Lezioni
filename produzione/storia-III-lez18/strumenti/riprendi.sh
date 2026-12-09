#!/bin/bash
# Dopo l'arrivo delle voci Kore: scarica, trascrive, controlla, rifa' le schede con voce, codifica, sottotitoli, dispensa, controllo rapido.
set -x
cd /home/user/Lezioni && git fetch -q origin voci-storia-III-lez18
mkdir -p /home/user/w/voci_dl && git archive origin/voci-storia-III-lez18 scambio/storia-III-lez18 | tar -x -C /home/user/w/voci_dl
cp /home/user/w/voci_dl/scambio/storia-III-lez18/vox/*.wav /home/user/w/vox/ 
cp /home/user/w/voci_dl/scambio/storia-III-lez18/vox/ESITI* /home/user/w/consegna/ 2>/dev/null
cp /home/user/w/voci_dl/scambio/storia-III-lez18/testi_voci.json /home/user/w/testi_voci.json
cd /home/user/w/code
python3 asr_voci.py /home/user/w/vox /home/user/w/voci_asr > asr_voci.log 2>&1
python3 check_voci.py > check_voci.log 2>&1
cat check_voci.log
