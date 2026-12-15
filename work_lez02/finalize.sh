#!/bin/sh
# DOPO l'arrivo delle voci (INTRO1_N, INTRO2_N, RIT_0, VER_0): rifà i pezzi con voce, riassembla, controlla, prepara la consegna.
set -e
cd /home/user/w/prod
cd /home/user/w/voci && git fetch -q origin voci-moda-laboratori-III-IV-lez02 && git merge -q --ff-only FETCH_HEAD; cd /home/user/w/prod
rm -f ../out/AN*.mp4.ok ../out/F_AN*.ok ../out/COV*.ok ../out/F_COV*.ok ../out/VER.mp4.ok ../out/F_VER*.ok ../out/COV*_b.mp4.ok
for p in 1 2; do python3 build_parts.py $p; python3 assemble.py $p; python3 dispensa.py $p; python3 sub.py $p; done
