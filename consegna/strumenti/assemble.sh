#!/bin/sh
set -e
cd /tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez05/seg
O=../orig.mp4
cp_() { ffmpeg -v error -y -ss $1 -t $2 -i $O -an -c:v copy -f mpegts $3; }
cp_ 0 1191.533333 p0.ts
cp_ 1677.6 755.733333 p2.ts
cp_ 2607.266667 50.9 p4.ts
cp_ 3207.266667 352.7 p6.ts
printf "file 'p0.ts'\nfile 'A.ts'\nfile 'p2.ts'\nfile 'B.ts'\nfile 'p4.ts'\nfile 'C.ts'\nfile 'p6.ts'\n" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i $O -map 0:v -map 1:a -c copy -movflags +faststart ../new.mp4
ls -l ../new.mp4
