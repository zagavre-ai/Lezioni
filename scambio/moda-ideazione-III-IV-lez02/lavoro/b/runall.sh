#!/bin/bash
cd /tmp/claude-0/s/185325064225/scratchpad/w/b
for kp in "0 1" "1 4" "2 18" "3 26" "4 32" "5 47" "6 59" "7 66"; do
  set -- $kp
  [ -f ../.ok_sl$1 ] && continue
  python3 build_prof.py $1 $2 >> ../runall.log 2>&1 && touch ../.ok_sl$1
done
touch ../.fatto_sl
