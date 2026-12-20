from engine import *
SEG=[(s['inizio'],s['fine']) for s in TR]
PAGES={}  # chiave slide -> numero di pagina
def build_pages():
    n=1
    for p in PEZZI.values():
        for c in p['cues']:
            if c[1] not in PAGES: n+=1; PAGES[c[1]]=n
build_pages()
def keep_intervals(iv,junk=CUT_JUNK):
    a,b=iv
    segs=[s for s in SEG if s[0]>=a-0.05 and s[1]<=b+0.05]
    # inizio/fine ai margini del silenzio
    prev=[s for s in SEG if s[1]<a]; nxt=[s for s in SEG if s[0]>b]
    st=max(a-0.2,(prev[-1][1]+a)/2 if prev else 0)
    en=min(b+0.3,(b+nxt[0][0])/2 if nxt else 1e9)
    # tagli: spazzatura e pause lunghe
    cuts=[]
    for j0,j1 in junk:
        if j0>=a and j1<=b: cuts.append((j0-0.05,j1+0.05))
    allsegs=[s for s in segs if not any(j[0]-0.1<=s[0] and s[1]<=j[1]+0.1 for j in junk)]
    for s0,s1 in zip(allsegs,allsegs[1:]):
        gap=s1[0]-s0[1]
        if gap>2.5: cuts.append((s0[1]+0.5,s1[0]-0.5))
    cuts.sort(); out=[];t=st
    for c0,c1 in cuts:
        if c0>t: out.append((t,c0)); t=max(t,c1)
        else: t=max(t,c1)
    out.append((t,en))
    # unisci i tagli adiacenti
    return [(round(x,3),round(y,3)) for x,y in out if y-x>0.05]
def src2clip(kept,ts):
    acc=0
    for x,y in kept:
        if x<=ts<=y: return acc+ts-x
        if ts<x: return acc
        acc+=y-x
    return acc
def prof_gain():
    p=OUT+'/prof_gain.json'
    if os.path.exists(p): return json.load(open(p))['db']
    x=load_audio_filtered(0,1312)
    l=lufs(x); db=-16-l+0.0; json.dump({'lufs':l,'db':db},open(p,'w')); return db
AF="highpass=f=70,afftdn=nr=6:nf=-45"
def load_audio_filtered(a,b):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',SRC,'-vn','-af',AF,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
CAMF="crop=180:135:848:337,scale=412:309:flags=lanczos,hqdn3d=3:2:4:3,unsharp=5:5:0.6,eq=contrast=1.04:saturation=1.05"
def cover_img(with_cam=True,lit=None): 
    import scenes
    return scenes.cover(1.0e9,with_cam=with_cam)
def prof_clip(name,gain_db):
    P=PEZZI[name]; kept=keep_intervals(P['iv']); D=sum(y-x for x,y in kept); N=int(round(D*FPS))
    # stati
    cues=P['cues']; states=[]
    if name=='D0':
        import scenes
        im=scenes.cover(1e9,with_cam=True); states=[(im,N)]
    else:
        tl=[(src2clip(kept,t),k,l) for t,k,l in cues]
        tl[0]=(0.0,)+tl[0][1:]
        prev=None
        for i,(t,k,l) in enumerate(tl):
            f0=int(round(t*FPS)); f1=int(round(tl[i+1][0]*FPS)) if i+1<len(tl) else N
            if f1<=f0: continue
            im=SL.render_slide(k,l,PAGES[k]).convert('RGB')
            nb=0
            if prev is not None:
                nb=6 if prev[0]!=k else 4; nb=min(nb,f1-f0)
                for j in range(1,nb+1):
                    states.append((Image.blend(prev[1],im,ease(j/(nb+1))),1))
            states.append((im,f1-f0-nb)); prev=(k,im)
    # nel caso di Fine: totale fotogrammi
    tot=sum(n for _,n in states)
    if tot<N: states[-1]=(states[-1][0],states[-1][1]+N-tot)
    listf,total=frames_to_video(states,OUT+f'/{name}_base')
    base=OUT+f'/{name}_base.mp4'; encode(listf,total,base,bg=(name=='D0'),fadecol='black',crf=14)
    # composizione con webcam e audio
    parts=[];vf=[];af=[]
    for i,(x,y) in enumerate(kept):
        vf.append(f"[1:v]trim={x}:{y},setpts=PTS-STARTPTS[v{i}]"); af.append(f"[1:a]atrim={x}:{y},asetpts=PTS-STARTPTS[a{i}]")
    n=len(kept)
    fc=';'.join(vf+af)+';'+''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0[cv];"+''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1[ca];"
    fc+=f"[cv]{CAMF}[cam];[0:v][cam]overlay=1428:148:shortest=0:eof_action=pass,format=yuv420p[v];[ca]{AF},volume={gain_db:.2f}dB,afade=t=in:st=0:d=0.03,afade=t=out:st={D-0.03:.3f}:d=0.03,aformat=sample_rates=48000:channel_layouts=stereo[a]"
    outv=OUT+f'/{name}.mp4'; outa=OUT+f'/{name}.wav'
    run(['ffmpeg','-v','error','-y','-i',base,'-i',SRC,'-filter_complex',fc,'-map','[v]','-frames:v',str(total),'-r','30','-an','-c:v','libx264','-preset','veryfast','-crf','19','-g','60',outv,
         '-map','[a]','-t',f'{total/FPS:.4f}','-c:a','pcm_s16le',outa])
    json.dump({'kept':kept,'frames':total},open(OUT+f'/{name}.json','w'))
    return total
if __name__=='__main__':
    import sys
    g=prof_gain(); print('gain',g)
    for n in sys.argv[1:]:
        print(n,prof_clip(n,g),flush=True)
