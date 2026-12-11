set -e
cd /work/lez10
ffmpeg -v error -y -i "Lezione 10 - Ausiliari.mp4" -vn -ac 1 -ar 48000 orig.wav
ffmpeg -v error -y -i orig.wav -af "highpass=f=70,afftdn=nr=6:nf=-45" pulito0.wav
L=$(ffmpeg -nostats -i pulito0.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
echo "I=$L"
G=$(python3 -c "print(round(-16-($L),2))")
ffmpeg -v error -y -i pulito0.wav -af "volume=${G}dB,alimiter=limit=0.85:level=disabled" pulito.wav
echo "gain=$G"
# timbre: livello sopra 4k meno livello sopra 100 Hz
for f in orig pulito; do
 a=$(ffmpeg -nostats -i $f.wav -af "highpass=f=4000,astats=metadata=0" -f null - 2>&1 | grep "RMS level dB" | tail -1 | awk '{print $NF}')
 b=$(ffmpeg -nostats -i $f.wav -af "highpass=f=100,astats=metadata=0" -f null - 2>&1 | grep "RMS level dB" | tail -1 | awk '{print $NF}')
 echo "$f >4k=$a >100=$b"
done
