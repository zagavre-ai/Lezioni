import json, os, sys, subprocess, numpy as np, wave
from build_prof import *
from pages import PAGES
SR=48000
PUL=None
def pul():
    global PUL
    if PUL is None:
        w=wave.open('out/prof_pulito.wav');PUL=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    return PUL
def ranges(A,B):
    r=[];cur=A
    for a,b in removed:
        if b<=A or a>=B: continue
        if a>cur: r.append((cur,a))
        cur=max(cur,b)
    r.append((cur,B));return r
def piece_audio(A,B):
    x=pul();parts=[]
    for a,b in ranges(A,B):
        s=x[int(a*SR):int(b*SR)].copy();f=int(0.012*SR)
        if len(s)>2*f:
            s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        parts.append(s)
    return np.concatenate(parts)
def build_piece(k,scene_fn,name):
    """k=0 intro, 1..6 argomenti"""
    A,B=CUTS[k],CUTS[k+1]
    if k==6:B=frame(1511.6)
    D=newt(B)-newt(A); n=int(round(D*30)); D=n/30
    rel=lambda o:newt(o)-newt(A)
    wd=os.path.abspath(f'out/prof{k}');os.makedirs(wd,exist_ok=True)
    lst=scene_fn(k,rel,D,wd)
    concat_to_mp4(lst,f'{wd}/base.mp4')
    rr=ranges(A,B); fl='';ins=''
    for i,(a,b) in enumerate(rr): fl+=f"[1:v]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS[c{i}];"
    fl+=''.join(f'[c{i}]' for i in range(len(rr)))+f"concat=n={len(rr)}:v=1:a=0[cc];[cc][2:v]alphamerge[ca];[0:v][ca]overlay=1520:120:format=auto,format=yuv420p[v]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{wd}/base.mp4','-i','out/circ_full.mp4','-loop','1','-i','out/mask.png','-filter_complex',fl,'-map','[v]','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','12','-an',f'out/{name}_v.mp4'],check=True)
    a=piece_audio(A,B);ln=int(D*SR)
    a=np.pad(a,(0,max(0,ln-len(a))))[:ln]
    wr=wave.open(f'out/{name}_a.wav','wb');wr.setnchannels(1);wr.setsampwidth(2);wr.setframerate(SR);wr.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes());wr.close()
    print(name,'dur',D,'frames',n,flush=True)
def scene_arg(k,rel,D,wd):
    cs=[c for c in C if c['arg']==k]
    sl=group(cs,0);out=[];pg0=PAGES['prof'][k]
    for j,s in enumerate(sl):
        t0=0 if j==0 else rel(s[0]['t'])-0.15
        t1=D if j==len(sl)-1 else rel(sl[j+1][0]['t'])-0.15
        dur=round((t1-t0)*30)/30
        reg=s[0]['reg']
        sc={'label':'ARGOMENTO %d · %s'%(k,TITLES[k].upper()),'title':reg if k>1 else ('Identità e tutela del Made in Italy' if j<99 else reg),'materia':MAT,'pagina':pg0+j,'kw':keywords(s,reg),'circle':True,'y0':200,
            'cards':[{'t':rel(c['t'])-t0,'html':card_html(c['testo'])} for c in s],'dur':dur,'fineT':dur+1}
        win=[(0,0.8)]+[(c['t']-0.1,c['t']+0.7) for c in sc['cards']]
        lst=render_scene('/work/prod/prof.html',sc,dur,f'{wd}/s{j:02d}',win)
        out+=lst
    return out


def scene_cover(k,rel,D,wd):
    from make_anim import cover_scene
    sc=cover_scene(True,True)
    return render_scene('/work/prod/cover.html',sc,D,f'{wd}/s00',[(0,0.1)])

if __name__=='__main__':
    for k in map(int,sys.argv[1:]): build_piece(k,scene_cover if k==0 else scene_arg,f'PROF{k}')
