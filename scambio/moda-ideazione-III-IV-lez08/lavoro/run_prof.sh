#!/bin/bash
cd /home/user/work/build
declare -A P=( [R01]=2 [R02]=13 [R03]=17 [R04]=21 [R05]=29 [R06]=30 [R07]=39 [R08]=43 [R09]=49 [R10]=57 )
for r in R01 R02 R03 R04 R05 R06 R07 R08 R09 R10; do
  [ -f pezzi/$r.ok ] && continue
  python3 build_run.py $r ${P[$r]} > pezzi/$r.log 2>&1 && touch pezzi/$r.ok
done
touch pezzi/TUTTE.ok
