import json,subprocess,sys
C=json.load(open('cuts.json'));SRC='../Lezione.2.-.Preparazione.pt.2.mp4'
k=sys.argv[1];keep=C[k]['keep']
sel='+'.join(f"between(t,{a},{b})" for a,b in keep)
fc=(f"[0:v]crop=62:62:779:406,scale=124:124:flags=lanczos,eq=contrast=1.04:saturation=1.08,select='{sel}',setpts=N/(30*TB)[tv];"
    f"[0:a]aselect='{sel}',asetpts=N/(48000*TB),aresample=48000[ta]")
cmd=['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',fc,'-map','[tv]','-r','30','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',f'../p1/tondo_{k}.mp4','-map','[ta]','-ac','1','-c:a','pcm_s16le',f'../p1/raw_{k}.wav']
subprocess.run(cmd,check=True)
