#!/bin/bash
p=$1; O=/tmp/claude-0/s/954032300264/scratchpad/lez5/out
V=$O/P$p/parte${p}_cat.mp4; F=$O/fin/Laboratori_Lez5_Parte${p}_1080p.mp4
m=$(ffmpeg -v info -i $V -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null - 2>&1)
j=$(echo "$m" | sed -n '/^{/,/^}/p')
g(){ echo "$j" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
af="loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
echo "misura prima: I=$(g input_i) TP=$(g input_tp)" > $O/fin/vol$p.txt
ffmpeg -v error -y -i $V -c:v libx264 -preset veryfast -crf 19 -g 60 -pix_fmt yuv420p -r 30 -af "$af" -c:a aac -b:a 192k -ar 48000 -movflags +faststart $F && touch $O/fin/P$p.ok
