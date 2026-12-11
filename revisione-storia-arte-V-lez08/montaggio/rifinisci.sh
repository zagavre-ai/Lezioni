#!/bin/bash
# uso: bash rifinisci.sh  (dopo che le voci R2 sono in /tmp/w/voxr o in scambio/.../vox)
cd /tmp/w
cd /home/user/Lezioni && git fetch -q origin voci-storia-arte-V-lez08 && for f in $(git ls-tree --name-only origin/voci-storia-arte-V-lez08 scambio/storia-arte-V-lez08/vox/ | grep R2); do git show origin/voci-storia-arte-V-lez08:$f > /tmp/w/voxr/$(basename $f); done; git show origin/voci-storia-arte-V-lez08:scambio/storia-arte-V-lez08/testi_voci.json > /tmp/w/testi_voci.json; cd /tmp/w
rm -f build/COVER.mkv build/P5.mkv build/S6.mkv build/MAP.mkv
python3 trasc_voci.py   # trascrive anche le R2 (aggiornare voci_trasc.json)
python3 pieces_k.py COVER P5 MAP && python3 pieces_s.py S6
rm -f build/1_BR* build/2_BR*
python3 assemble.py 1 && python3 assemble.py 2
rm -rf fin/*.gruppi fin/*.mp4
CRF=20 python3 /home/user/Lezioni/kit/tools/finale_a_pezzi.py lista_Parte1.txt fin/Storia_arte_Lez8_Parte1_1080p.mp4
python3 /home/user/Lezioni/kit/tools/finale_a_pezzi.py lista_Parte2.txt fin/Storia_arte_Lez8_Parte2_1080p.mp4
