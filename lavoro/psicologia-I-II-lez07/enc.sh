#!/bin/bash
# codifica finale: video xfade (x264 veryfast CRF19) + audio normalizzato AAC 192k
cd /tmp/w
IN=$(python3 -c "import json;print(' '.join('-i sc/%s.mkv'%k for k in json.load(open('asm_meta.json'))['ordine']))")
ffmpeg -y -v error $IN -filter_complex_script asm_fc.txt -map "[x$(( $(python3 -c "import json;print(len(json.load(open('asm_meta.json'))['ordine']))")-1 ))]" -r 30 -c:v libx264 -preset veryfast -crf ${CRF:-19} -maxrate 16M -bufsize 32M -pix_fmt yuv420p -an vfin.mp4 && touch vfin.ok
