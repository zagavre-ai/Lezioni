set -e
cd /tmp/claude-0/s/859877325679/scratchpad/w
ffmpeg -v error -y -i "/tmp/claude-0/s/859877325679/scratchpad/lez/Lezione 18/Lezione 18 - Il costume del _700.mp4" -filter_complex_script fc.txt -map "[V]" -c:v libx264 -preset veryfast -crf 14 -r 30 prof_circ.mp4 -map "[A]" -c:a pcm_s16le -ac 1 prof.wav
touch prof.ok
