#!/bin/bash
cd /home/user/Lezioni/lavoro
for n in "$@"; do python3 monta_prof.py $n > out/log_$n.txt 2>&1 && touch out/$n.fatto; done
