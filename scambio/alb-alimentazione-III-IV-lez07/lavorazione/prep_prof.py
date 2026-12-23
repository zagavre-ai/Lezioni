import json, subprocess, numpy as np, os
W='/tmp/w'; V=f'{W}/mat/Lezione 7/Lezione 7 - Grassi e oli.mp4'
P=json.load(open(f'{W}/pause.json'))
END=2816.0
# pezzi tenuti: si tolgono le pause oltre 1,2 s lasciando 0,3 s a ogni lato (restano 0,6 s)
cuts=[(a+0.3,b-0.3) for a,b in P if b-a>1.2 and b<END]
pieces=[];cur=0.0
for a,b in cuts:
    pieces.append((cur,a)); cur=b
pieces.append((cur,END))
sn=lambda x: round(x*30)/30
pieces=[(sn(a),sn(b)) for a,b in pieces]
json.dump(pieces,open(f'{W}/prod/pieces.json','w'))
print(len(pieces), sum(b-a for a,b in pieces))
def sh(c): subprocess.run(c,check=True)
# audio: filtro dei bassi, riduzione leggera del rumore
if not os.path.exists(f'{W}/proc.wav'): sh(['ffmpeg','-v','error','-y','-i',f'{W}/src.wav','-af','highpass=f=80,afftdn=nr=6:nf=-45:tn=0','-ar','48000',f'{W}/proc.wav'])
r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{W}/proc.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0]); print('proc LUFS',I)
g=-16.0-I
# fade 15 ms ai bordi di ogni pezzo, poi guadagno e limitatore (picco <= -1 dBTP)
fl=[];lab=''
for i,(a,b) in enumerate(pieces):
    d=b-a
    fl.append(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={d-0.015:.3f}:d=0.015[a{i}]'); lab+=f'[a{i}]'
fl.append(f'{lab}concat=n={len(pieces)}:v=0:a=1,volume={g:.3f}dB,alimiter=limit=0.85:level=disabled[a]')
sh(['ffmpeg','-v','error','-y','-i',f'{W}/proc.wav','-filter_complex',';'.join(fl),'-map','[a]','-ar','48000',f'{W}/prof_audio.wav'])
# tondo: ritaglio sul volto, ingrandito, correzione colore leggera (select per non riempire la memoria)
sel='+'.join(f'between(t,{a:.4f},{b-0.0166:.4f})' for a,b in pieces)
vf=f"select='{sel}',setpts=N/30/TB,crop=52:52:784:416,scale=280:280:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.06:saturation=1.05:brightness=0.01"
sh(['ffmpeg','-v','error','-y','-i',V,'-vf',vf,'-r','30','-an','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'{W}/prof_tondo.mp4'])
print('fatto')
