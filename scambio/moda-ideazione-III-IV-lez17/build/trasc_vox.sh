cd /home/user/Lezioni
for f in A1_APPROF A2_APPROF A3_APPROF A4_APPROF A5_APPROF BENV COMPITI GLOSS M1_MAPPA M2_MAPPA M3_MAPPA M4_MAPPA M5_MAPPA P1_RIPASSO P2_RIPASSO P3_RIPASSO P4_RIPASSO P5_RIPASSO RIPASSO_FIN; do
 TELESIO_ASR=/work/asr python3 kit/tools/trascrivi.py /work/vox/$f.wav /work/vox/$f >/dev/null 2>&1
done; touch /work/vox/trasc.fatto
