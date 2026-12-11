import json, os, re, subprocess, sys, numpy as np, wave
sys.path.insert(0,'/tmp/claude-0/s/025261202947/scratchpad/lez05/build')
from lib import *
from slides import S
from playwright.sync_api import sync_playwright
R='/tmp/claude-0/s/025261202947/scratchpad/lez05'; SRC=f'{R}/Lezione.5.-.Tessitura.pt.2.mp4'
FPS=30; SRATE=48000
seg=json.load(open(f'{R}/trasc.json')); gaps=json.load(open(f'{R}/gaps.json'))
def fr(t): return int(round(t*FPS))
# pezzi della prof: (id, primo segmento, ultimo segmento)
PIECES={'P0':(0,4),'P1':(5,8),'A1':(9,29),'A2':(30,92),'A3':(93,106),'A4':(107,200),'A5':(201,252),'A6':(253,310)}
def wavread(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16)
_clean=None
def clean():
    global _clean
    if _clean is None:
        x=wavread(f'{R}/prof_clean.wav'); _clean=np.concatenate([x[1200:],np.zeros(1200,np.int16)])  # compensa il ritardo di 25 ms del filtro
    return _clean
def piece_edges(pid):
    i0,i1=PIECES[pid]; a=seg[i0]; b=seg[i1]
    t0=a['parole'][0][0]; t1=b['fine']
    prev=seg[i0-1]['fine'] if i0>0 else 0.0; nxt=seg[i1+1]['inizio'] if i1+1<len(seg) else 2468.6
    pre=max(0.0,min(0.6,t0-prev-0.1)); post=max(0.0,min(0.5,nxt-t1-0.1))
    return t0,t1,pre,post
def kept(pid):
    t0,t1,pre,post=piece_edges(pid)
    f0=fr(t0-pre); f1=fr(t1+post)
    cuts=[]
    for g0,g1 in gaps:
        if g0>=t0-0.01 and g1<=t1+0.01:
            cuts.append((fr(g0+0.3),fr(g1-0.3)))
    iv=[]; cur=f0
    for a,b in cuts:
        iv.append((cur,a)); cur=b
    iv.append((cur,f1)); return f0,f1,iv
def pt(pid,src_t):  # secondi sorgente -> secondi nel pezzo
    f0,f1,iv=kept(pid); f=fr(src_t); acc=0
    for a,b in iv:
        if f<a: return acc/FPS
        if f<b: return (acc+f-a)/FPS
        acc+=b-a
    return acc/FPS
def audio_piece(pid):
    f0,f1,iv=kept(pid); x=clean(); out=[]
    for k,(a,b) in enumerate(iv):
        s=x[a*1600:b*1600].astype(np.float32)
        n=int(0.012*SRATE)
        if k>0: s[:n]*=np.linspace(0,1,n)
        if k<len(iv)-1: s[-n:]*=np.linspace(1,0,n)
        out.append(s)
    y=np.concatenate(out); n=int(0.03*SRATE); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n)
    return y.astype(np.int16)
def render_states(states, pid):
    paths=[]
    with sync_playwright() as p:
        b=browser(p); pg=b.new_page(viewport={'width':1920,'height':1080})
        for i,h in enumerate(states):
            f=f'{B}/states/{pid}_{i:03d}.html'; open(f,'w').write(h); pg.goto('file://'+f); pg.wait_for_timeout(120)
            png=f'{B}/states/{pid}_{i:03d}.png'; pg.screenshot(path=png); paths.append(png)
        b.close()
    return paths
def compose(pid, pngs, starts, total_f):
    """pngs[i] visibile da starts[i] (secondi nel pezzo); xfade 0,3 s; overlay della prof nel tondo."""
    f0,f1,iv=kept(pid); fd=0.3
    ins=[]; fc=[]
    n=len(pngs); bounds=[fr(s) for s in starts]+[total_f]
    for i,pn in enumerate(pngs):
        d=(bounds[i+1]-bounds[i])/FPS + (fd if i<n-1 else 0)
        ins+=['-loop','1','-framerate','30','-t',f'{d:.4f}','-i',pn]
    k=n
    for a,b in iv:
        ins+=['-ss',f'{a/FPS:.4f}','-t',f'{(b-a)/FPS:.4f}','-i',SRC]
    ins+=['-loop','1','-framerate','30','-i',f'{B}/mask128.png']
    mi=k+len(iv)
    # catena xfade
    prev='[0:v]'
    for i in range(1,n):
        off=bounds[i]/FPS
        fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={fd}:offset={off:.4f}[x{i}]'); prev=f'[x{i}]'
    bg=prev if n>1 else '[0:v]'
    cams=''.join(f'[{k+j}:v]setpts=PTS-STARTPTS,fps=30[c{j}];' for j in range(len(iv)))
    fc.append(cams+''.join(f'[c{j}]' for j in range(len(iv)))+f'concat=n={len(iv)}:v=1:a=0,crop=60:60:780:407,scale=128:128:flags=lanczos,eq=contrast=1.06:saturation=1.08:brightness=0.015,unsharp=5:5:0.7,format=yuva420p[cam]')
    fc.append(f'[{mi}:v]format=gray[m]')
    fc.append('[cam][m]alphamerge[camm]')
    D=total_f/FPS
    fc.append(f'{bg}[camm]overlay=1616:120:shortest=1,format=yuv420p,fade=t=in:st=0:d=0.3:color=white,fade=t=out:st={D-0.3:.4f}:d=0.3:color=white[v]')
    out=f'{B}/pieces/{pid}_v.mp4'
    cmd=['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[v]','-frames:v',str(total_f),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-an',out]
    subprocess.run(cmd,check=True); return out
def build(pid):
    f0,f1,iv=kept(pid); total_f=sum(b-a for a,b in iv)
    y=audio_piece(pid); assert abs(len(y)-total_f*1600)<=1600*0+1,(len(y),total_f*1600)
    w=wave.open(f'{B}/pieces/{pid}_a.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SRATE); w.writeframes(y.tobytes()); w.close()
    meta={'id':pid,'frames':total_f,'sec':total_f/FPS,'src':[f0/FPS,f1/FPS],'intervals':iv}
    states=[];starts=[];page0=int(os.environ.get('PAGE0','1'))
    if pid=='P0':
        for t,hi in [(0,-1),(1.0,3),(18.2,4),(21.5,5)]:
            states.append(copertina_html(True,hi=hi,page=None)); starts.append(0.0 if t==0 else pt('P0',t))
    elif pid=='P1':
        page=int(os.environ.get('PAGE_P1','1'))
        # evidenzia l'argomento di cui la prof parla: sicurezza/controllo (1.0 s), treccia e rete, non tessuti, accoppiati
        seq=[(0,-1),(49.0,0),(56.3,1),(71.3,2)]
        for t,hi in seq: states.append(argomenti_html(hi,page)); starts.append(pt('P1',t))
        starts[0]=0.0
    else:
        a=int(pid[1]); lab=f'TESSITURA · PARTE II · {a} · {ARG[a-1]["brev"].upper()}'
        pg=int(os.environ.get('PAGE_'+pid,'1'))
        for si,(title,kw,cards) in enumerate(S[a]['slides']):
            for ci,(t,txt) in enumerate(cards):
                states.append(slide_html(lab,title,[c[1] for c in cards],kw,pg+si,ci+1)); starts.append(pt(pid,t) if not(si==0 and ci==0) else 0.0)
        meta['cards']=[[round(s,2)] for s in starts]
    # tempi crescenti e minimi 0,5 s
    for i in range(1,len(starts)):
        if starts[i]<starts[i-1]+0.6: starts[i]=starts[i-1]+0.6
    pngs=render_states(states,pid)
    meta['starts']=starts; meta['states']=len(states)
    compose(pid,pngs,starts,total_f)
    json.dump(meta,open(f'{B}/pieces/{pid}.json','w'))
    print(pid,'ok',total_f/FPS,'s',len(states),'stati',flush=True)
if __name__=='__main__':
    for pid in sys.argv[1:]: build(pid)
