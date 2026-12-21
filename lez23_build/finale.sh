#!/bin/bash
# uso: finale.sh   (dopo aver copiato le voci mancanti in vox/ e normalizzate in vn/, trascritte in trv/)
cd /home/user/work/b
rm -f fc/COVER* fc/VERIF* fc/RIPFIN* fc/COMPITI* fc/list.txt
rm -rf sc/VERIF sc/VERIF.mp4
python3 bk.py render >/dev/null 2>&1          # rigenera i lavori mancanti (VERIF) e jobs.json
python3 asm.py || exit 1
V=out/Scienze_umane_Lez23_Parte1_1080p.mp4
ffmpeg -v error -y -i video_only.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest $V
python3 sub.py
ffprobe -v error -show_entries format=duration,size:stream=nb_frames -of compact $V
ffmpeg -i $V -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
