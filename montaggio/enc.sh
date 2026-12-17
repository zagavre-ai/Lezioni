#!/bin/bash
# uso: enc.sh PARTE  -> out/LabCucina_Lez9_ParteN_1080p.mp4
P=$1;IT=/tmp/claude-0/s/226553044079/scratchpad/lez/items;O=/tmp/claude-0/s/226553044079/scratchpad/lez/out/LabCucina_Lez9_Parte${P}_1080p.mp4
nice -n 5 ffmpeg -v error -y -f concat -safe 0 -i $IT/list$P.txt -i $IT/final$P.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 19 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart $O && echo FATTO $O
