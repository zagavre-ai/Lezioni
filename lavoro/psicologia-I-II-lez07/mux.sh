#!/bin/bash
cd /tmp/w
G=$(python3 -c "import json;j=json.load(open('asm_loud.json'));print(round(-16-float(j['input_i']),2))")
ffmpeg -y -v error -i vfin.mp4 -f f32le -ar 48000 -ac 2 -i asm_audio.f32 -map 0:v -map 1:a -af "volume=${G}dB,alimiter=limit=0.62:level=disabled" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart Psicologia_Lez7_Parte1_1080p.mp4 && touch mux.ok
