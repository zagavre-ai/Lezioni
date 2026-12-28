cd /tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez08
t0=$(python3 -c "print(27254/30)"); t1=$(python3 -c "print(37364/30)")
nice -n 5 ffmpeg -y -v error -threads 2 -i p2_vimeo.mp4 -i build/panel0.mkv -i build/foot0.mkv -i build/panel1.mkv -i build/foot1.mkv \
 -filter_complex "[1:v]setpts=PTS+$t0/TB[p0];[2:v]setpts=PTS+$t0/TB[f0];[3:v]setpts=PTS+$t1/TB[p1];[4:v]setpts=PTS+$t1/TB[f1];[0:v][p0]overlay=60:352:eof_action=pass[a];[a][f0]overlay=1690:998:eof_action=pass[b];[b][p1]overlay=60:352:eof_action=pass[c];[c][f1]overlay=1690:998:eof_action=pass,format=yuv420p[v]" \
 -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 19 -r 30 -c:a copy -movflags +faststart out/Letteratura_Lez8_Parte2_1080p_v2.mp4 > enc.log 2>&1 && touch enc.ok
