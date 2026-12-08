import json,os,subprocess,sys
sys.path.insert(0,'.')
W='/tmp/claude-0/s/511019602016/scratchpad/w/'
SRC=W+'mat/LEZIONE 19 L_EUROPA DEL SEICENTO E LA GUERRA DEI TRENT_ANNI.mp4'
CLEAN=W+'build/out/clean.wav'
segs=json.load(open(W+'tr/trasc.json'))
RANGES={'DINTRO':(0.65,112.75),'DA1a':(112.75,1342.74),'DA1b':(1342.74,2261.65),'DA1c':(2261.65,2682.95),
        'DA2':(2682.95,3573.75),'DA3a':(3573.75,4281.73),'DA3b':(4281.73,4646.30)}
def keep(a,b,soglia=2.5,m=0.5):
    S=[s for s in segs if s['fine']>a and s['inizio']<b]
    iv=[];cur=[a,None];prev=None
    for s in S:
        if prev is not None and s['inizio']-prev['fine']>soglia:
            cur[1]=prev['fine']+m; iv.append(tuple(cur)); cur=[s['inizio']-m,None]
        prev=s
    cur[1]=b; iv.append(tuple(cur)); return iv
def omap_fn(iv):
    acc=[];t=0
    for s,e in iv: acc.append((s,e,t)); t+=e-s
    def f(x):
        for s,e,o in acc:
            if x<=e: return o+max(0,min(x,e)-s)
        return t
    f.dur=t; return f
def pulisci():
    if os.path.exists(CLEAN): return
    subprocess.run(['ffmpeg','-y','-v','error','-i',SRC,'-vn','-ac','1','-ar','48000','-af','highpass=f=80,afftdn=nr=6:nf=-45:tn=0','-c:a','pcm_s16le',CLEAN],check=True)
def piece(name):
    a,b=RANGES[name]; iv=keep(a,b); f=omap_fn(iv)
    n=int(round(f.dur*30)); dur=n/30
    fa=[];fv=[]
    for i,(s,e) in enumerate(iv):
        fa.append(f"[1:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e-s-0.02:.3f}:d=0.02[a{i}]")
        fv.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}]")
    k=len(iv); CX,CY=(661,409) if name=='DINTRO' else (857,342)
    fc=';'.join(fa+fv)+';'+''.join(f'[a{i}]' for i in range(k))+f'concat=n={k}:v=0:a=1,apad,atrim=0:{dur:.3f},asplit=2[A][A2];[A]anullsink;'+''.join(f'[v{i}]' for i in range(k))+f"concat=n={k}:v=1:a=0,fps=30,crop=179:134:{CX}:{CY},scale=412:310:flags=lanczos,eq=contrast=1.04:saturation=1.06:brightness=0.01,format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS[V]"
    open(f'out/{name}.fc','w').write(fc)
    subprocess.run(['ffmpeg','-y','-v','error','-i',SRC,'-i',CLEAN,'-filter_complex_script',f'out/{name}.fc','-map','[V]','-c:v','libx264','-preset','veryfast','-crf','14','-an','out/%s_cam.mp4'%name,'-map','[A2]','-c:a','pcm_s16le','-ar','48000','out/%s.wav'%name],check=True)
    json.dump(dict(iv=iv,dur=dur,n=n),open(f'out/{name}.json','w'))
    return f
if __name__=='__main__':
    pulisci()
    for nm in sys.argv[1:] or RANGES: 
        piece(nm); print('ok',nm,flush=True)
