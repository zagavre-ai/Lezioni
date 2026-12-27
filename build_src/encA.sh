#!/bin/bash
# audio a -16 LUFS con picco vero <= -1,5 dBTP (loudnorm a due passate, lineare), video copiato
N=$1; cd /home/user/work/build/out
J=$(ffmpeg -nostats -f concat -safe 0 -i concat_P$N.txt -vn -af loudnorm=I=-16:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | python3 -c "
import sys,re,json;t=sys.stdin.read();j=json.loads(re.findall(r'\{[^{}]*\}',t)[-1]);print('measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s'%(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset']))")
echo $J
ffmpeg -v error -y -f concat -safe 0 -i concat_P$N.txt -vn -af "loudnorm=I=-16:TP=-2.5:LRA=11:$J:linear=true,aresample=48000" -c:a aac -b:a 192k -ar 48000 aud_P$N.m4a
ffmpeg -v error -y -i Laboratori_Lez16_Parte${N}_1080p.mp4 -i aud_P$N.m4a -map 0:v -map 1:a -c copy -movflags +faststart tmp_P$N.mp4 && mv tmp_P$N.mp4 Laboratori_Lez16_Parte${N}_1080p.mp4
ffmpeg -nostats -i Laboratori_Lez16_Parte${N}_1080p.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:"
