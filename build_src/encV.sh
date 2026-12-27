#!/bin/bash
N=$1; cd /home/user/work/build/out
ffmpeg -v error -y -f concat -safe 0 -i concat_P$N.txt -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 Laboratori_Lez16_Parte${N}_1080p.mp4
