#!/bin/bash
# uso: enc.sh N   -> out/Laboratori_Lez16_ParteN_1080p.mp4
N=$1; cd /home/user/work/build/out
ffmpeg -v error -y -f concat -safe 0 -i concat_P$N.txt -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 -af alimiter=limit=0.8:level=disabled:attack=3:release=60 -c:a aac -b:a 192k -ar 48000 -movflags +faststart Laboratori_Lez16_Parte${N}_1080p.mp4
ls -l Laboratori_Lez16_Parte${N}_1080p.mp4
ffmpeg -nostats -i Laboratori_Lez16_Parte${N}_1080p.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E "I:|Peak"
