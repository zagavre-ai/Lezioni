#!/bin/bash
set -e
B=/home/user/work/build; REPO=/home/user/Lezioni; WT=/home/user/work/rev_push2
git -C $REPO fetch -q origin revisione-storia-V-lez11
git -C $REPO worktree remove --force $WT 2>/dev/null || true
git -C $REPO worktree add -q --detach $WT origin/revisione-storia-V-lez11
D=$WT/revisione-storia-V-lez11
V=Storia_Lez11_Parte1_1080p_v2.mp4
cp $B/$V $D/
(cd $D && sha256sum $V > $V.sha256 && split -b 90M -d -a 2 $V $V.parte_ && rm $V)
cp $B/consegna_v2/* $D/
cd $WT && git add -A revisione-storia-V-lez11
git commit -qm "lez11 v2 $(TZ=Europe/Rome date '+%d/%m/%Y %H:%M') ora italiana: D3 e D5 a fine frase, 3 mappe con margine (Storia_Lez11_Parte1_1080p_v2.mp4)"
git push -q origin HEAD:refs/heads/revisione-storia-V-lez11
echo PUSH_OK; git -C $REPO worktree remove --force $WT
