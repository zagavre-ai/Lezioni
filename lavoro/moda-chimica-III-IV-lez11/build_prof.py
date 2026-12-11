import json,subprocess,os
sil=json.load(open('sil.json'))
PIECES={'intro':(1.26,41.30),'A1':(41.49,508.13),'A2':(508.13,914.50),'A3':(915.82,1472.00),'A4':(1472.05,1985.85),'A5':(1985.87,2349.49),'concl':(2349.74,2500.98)}
cuts={}
for k,(s,e) in PIECES.items():
    keep=[];cur=s
    for a,b,d,pw,nw in sil:
        if pw not in('.','?') : continue
        if a+0.3<b-0.3 and a>s and b<e:
            keep.append((cur,a+0.3)); cur=b-0.3
    keep.append((cur,e)); cuts[k]=keep
json.dump(cuts,open('cuts.json','w'))
tot=0
for k,v in cuts.items():
    d=sum(b-a for a,b in v); tot+=d; print(k,len(v),round(d,1))
print(round(tot,1))
# per-piece: audio + tondo
cx,cy,r=810,437,29
for k,v in cuts.items():
    if os.path.exists(f'piece/{k}.ok'): continue
    vf=[];af=[];n=len(v)
    for i,(a,b) in enumerate(v):
        vf.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop={2*r}:{2*r}:{cx-r}:{cy-r}[v{i}]")
        af.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0,b-a-0.02):.3f}:d=0.02[a{i}]")
    fc=';'.join(vf+af)+';'+''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[vv][aa];[vv]fps=30,scale=240:240:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.06:saturation=1.1:brightness=0.02[vo];[aa]highpass=f=70,afftdn=nr=6:nf=-45[ao]'
    subprocess.run(['ffmpeg','-v','error','-y','-i','orig.mp4','-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',f'piece/{k}.mov'],check=True)
    open(f'piece/{k}.ok','w').write('1')
    print('fatto',k)
