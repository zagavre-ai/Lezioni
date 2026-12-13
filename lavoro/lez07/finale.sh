cd /work; mkdir -p out
for N in 1 2; do
 L=/work/parte_P$N.lista.txt
 M=$(ffmpeg -nostats -f concat -safe 0 -i $L -vn -af ebur128=peak=true -f null - 2>&1)
 I=$(echo "$M" | grep -A1 "Integrated loudness" | grep "I:" | tail -1 | awk '{print $2}')
 echo "parte $N prima: $I LUFS" >> /work/finale.log
 G=$(python3 -c "print(round(-16-($I)+1.2,2))")
 ffmpeg -y -v error -f concat -safe 0 -i $L -af "volume=${G}dB,alimiter=limit=0.5:attack=3:release=60:level=disabled" -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out/Chimica_Lez7_Parte${N}_1080p.mp4
 echo "parte $N fatta gain $G" >> /work/finale.log
done; touch /work/out/FATTO
