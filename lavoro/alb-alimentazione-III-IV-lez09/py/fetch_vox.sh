#!/bin/bash
# scarica voci e immagini dalla master (ramo voci-...), le mette in vox/ e img/
set -e
cd /home/user/Lezioni
T=alb-alimentazione-III-IV-lez09; L=/tmp/claude-0/s/518906046507/scratchpad/lav
git fetch -q origin voci-$T
git ls-tree -r --name-only FETCH_HEAD | grep "scambio/$T/" > $L/voci_files.txt || true
cat $L/voci_files.txt
for f in $(grep -Ei '\.(wav|mp3|flac|m4a|ogg)$' $L/voci_files.txt); do b=$(basename "$f"); git show FETCH_HEAD:"$f" > $L/vox/"$b"; done
for f in $(grep -Ei '\.(png|jpg|jpeg|webp)$' $L/voci_files.txt); do b=$(basename "$f"); git show FETCH_HEAD:"$f" > $L/img/"$b"; done
git show FETCH_HEAD:scambio/$T/DALLA_MASTER.txt > $L/DALLA_MASTER.txt 2>/dev/null || true
ls $L/vox $L/img | head -80
