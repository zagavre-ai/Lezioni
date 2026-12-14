#!/bin/bash
cd /tmp/w/build
[ -f lista.txt ] && [ -f audio.wav ] || python3 run_clips2.py > clips.log 2>&1 || exit 1
ffmpeg -v error -y -f concat -safe 0 -i lista.txt -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 -an -movflags +faststart video_solo.mp4 || exit 2
bash mux.sh out/StoriaArte_Lez9_Parte1_1080p.mp4 || exit 3
python3 make_vtt.py > vtt.log 2>&1
python3 deliver_pdf.py > pdf.log 2>&1
echo FATTO > chain.done
