# -*- coding: utf-8 -*-
# Rende i pezzi della prof: slide a card sincronizzate + tondo ripulito + audio (pause lunghe accorciate).
import json,os,subprocess,sys,numpy as np,wave
from PIL import Image
from playwright.sync_api import sync_playwright
from piano import PG,base
from tempi import seg_words
from pagine import MAT
V='/work/lez17/v.mp4'; OUT='/work/out'; PAD0=0.35; PAD1=0.30
w=wave.open('/work/lez17/a16.wav'); X=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
fr=320; n=len(X)//fr; DB=20*np.log10(np.sqrt((X[:n*fr].reshape(n,fr)**2).mean(1))+1e-9); DBs=np.convolve(DB,np.ones(3)/3,'same')
def runs(th=-33,minlen=0.1):
    sil=DBs<th;o=[];s=None
    for i,v in enumerate(sil):
        if v and s is None:s=i
        if not v and s is not None:
            if (i-s)*0.02>=minlen:o.append((s*0.02,i*0.02))
            s=None
    return o
R=runs()
def cutpoint(B0):
    lo,hi=B0-0.5,B0-0.03
    best=None
    for a,b in R:
        a2,b2=max(a,lo),min(b,hi)
        if b2-a2>0.08 and (best is None or b2-a2>best[1]-best[0]): best=(a2,b2)
    if best: return round((best[0]+best[1])/2,3)
    i0,i1=int(lo/0.02),int(hi/0.02); k=i0+int(np.argmin(DBs[i0:i1])); return round(k*0.02+0.01,3)
# parole (tempo, testo) di tutta la trascrizione, per riconoscere i confini di frase
WL=[]
for i in range(252): WL+= [(t,w) for t,w in seg_words(i)]
def fine_frase(t):
    prev=[w for tt,w in WL if tt<=t]
    return bool(prev) and prev[-1].rstrip()[-1:] in '.?!'
def tagli(S,E):
    # silenzi >1,2 s tra due frasi -> 0,6 s (si tengono 0,3 s per lato)
    cuts=[]
    for a,b in R:
        if a>=S and b<=E and b-a>1.2 and fine_frase(a+0.05): cuts.append((a+0.3,b-0.3))
    return cuts
BOUND={'INTRO':(1.3,None),'A1':(None,None),'A2':(None,None),'A3':(None,None),'A4':(None,None),'A5':(None,None)}
FIRST={'A1':113.1,'A2':726.26,'A3':1008.73,'A4':1509.3,'A5':2012.9}
KEYS=['INTRO','A1','A2','A3','A4','A5']
def limiti():
    C={k:cutpoint(FIRST[k]) for k in FIRST}
    S={'INTRO':1.3}; E={}
    for a,b in zip(KEYS[:-1],KEYS[1:]): E[a]=C[b]; S[b]=C[b]
    E['A5']=2090.9
    return S,E
def mapper(S,E,cuts):
    def m(t):
        r=0
        for a,b in cuts:
            if t>=b: r+=b-a
            elif t>a: r+=t-a
        return PAD0+(t-S)-r
    return m
def render_pagine(pg,spec,page_no,t_in_page_list,out_prefix,fps=30):
    pass
def fai(key,pgw):
    d=f'{OUT}/prof/{key}'; os.makedirs(d,exist_ok=True)
    S,E=limiti(); S,E=S[key],E[key]; cuts=tagli(S,E); m=mapper(S,E,cuts)
    Dtot=m(E)+PAD1
    pages=PG[key]['pages']; b=base(key)
    # istanti d'inizio pagina
    starts=[m(p['cards'][0]['t0']) for p in pages]
    starts[0]=0.0
    ends=starts[1:]+[Dtot]
    tl=[]   # (png, durata)
    last_png=None
    pgw.goto('file:///work/build/html/slide.html')
    for pi,p in enumerate(pages):
        spec=dict(label=PG[key]['title'].upper() if key!='INTRO' else 'IL ’600 EUROPEO',title=('Il costume barocco · Il ’600 europeo' if key=='INTRO' else PG[key]['title']),materia=MAT,pagina=b+pi,tondo=True,
                  cards=[dict(html=c['html'],t=m(c['t0'])-starts[pi] if not(pi==0 and ci==0) else 0.0) for ci,c in enumerate(p['cards'])],imgs=p['imgs'],kw=p['kw'],wide=p['wide'])
        if key=='INTRO': spec['title']='Il ’600 europeo'
        pgw.evaluate('p=>setPage(p)',spec)
        dur=ends[pi]-starts[pi]
        ev=[c['t'] for c in spec['cards']]
        def shot(t,name):
            pgw.evaluate(f'render({t})'); f=f'{d}/{name}.png'; pgw.screenshot(path=f); return f
        fs=[]  # (tempo_rel, png)
        for ci,e in enumerate(ev):
            nxt=ev[ci+1] if ci+1<len(ev) else dur
            if ci==0:
                f=shot(0.5,f'p{pi}_e0'); fs.append((0.0,f))   # prima card già presente: stato fisso
            else:
                for j in range(9):
                    f=shot(e+j/30,f'p{pi}_e{ci}_{j}'); fs.append((e+j/30,f))
                f=shot(e+0.31,f'p{pi}_e{ci}_h'); fs.append((e+0.3,f))
        # transizione dalla pagina precedente: dissolvenza 0.3 s
        first=fs[0][1]
        if last_png is not None:
            A=Image.open(last_png).convert('RGB');B=Image.open(first).convert('RGB')
            for j in range(9):
                f=f'{d}/x{pi}_{j}.png'; Image.blend(A,B,(j+1)/10).save(f); tl.append((f,1/30))
            used=9/30
        else: used=0.0
        # tempi: ogni stato dura fino al successivo
        for k,(t,f) in enumerate(fs):
            tn=fs[k+1][0] if k+1<len(fs) else dur
            dd=tn-t
            if k==0: dd-=used
            if dd>1e-4: tl.append((f,dd))
        last_png=fs[-1][1]
    with open(f'{d}/lista.txt','w') as L:
        for f,dd in tl: L.write(f"file '{f}'\nduration {dd:.5f}\n")
        L.write(f"file '{tl[-1][0]}'\n")
    # ffmpeg
    keep=[];cur=S
    for a,b2 in cuts: keep.append((cur,a));cur=b2
    keep.append((cur,E))
    expr='+'.join(f'between(t,{a:.3f},{b2:.3f})' for a,b2 in keep)
    vf=(f"[1:v]select='{expr}',setpts=N/FRAME_RATE/TB,crop=62:62:779:406,scale=124:124:flags=lanczos,unsharp=5:5:0.9,eq=contrast=1.06:saturation=1.10,"
        f"format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='if(lt(hypot(X-61.5,Y-61.5),61),255,0)',"
        f"tpad=start_duration={PAD0}:stop_duration={PAD1+0.5}:start_mode=clone:stop_mode=clone[t];"
        f"[0:v]fps=30,format=yuv420p[bg];[bg][t]overlay=1613:118:shortest=1,fade=t=in:st=0:d=0.3:color=white,fade=t={'out'}:st={Dtot-0.3:.3f}:d=0.3:color=white,trim=0:{Dtot:.3f},setpts=PTS-STARTPTS[v];"
        f"[1:a]aselect='{expr}',asetpts=N/SR/TB,highpass=f=70,afftdn=nr=6:nf=-45:nt=w,aresample=48000,adelay={int(PAD0*1000)}:all=1,apad=pad_dur={PAD1+0.5},atrim=0:{Dtot:.3f}[pa];"
        f"[2:a]aresample=48000,volume=0.5,atrim=0:{Dtot:.3f}[tr];[pa][tr]amix=inputs=2:normalize=0:duration=first,aresample=48000[a]")
    open(f'{d}/filtro.txt','w').write(vf)
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/lista.txt','-i',V,'-i','/home/user/Lezioni/kit/suoni/trans.wav','-filter_complex_script',f'{d}/filtro.txt','-map','[v]','-map','[a]',
         '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{Dtot:.3f}',f'{OUT}/prof_{key}.mp4']
    subprocess.run(cmd,check=True)
    json.dump(dict(key=key,S=S,E=E,cuts=cuts,Dtot=Dtot,starts=starts,pages=len(pages)),open(f'{OUT}/prof_{key}.json','w'))
    print(key,'durata',round(Dtot,1),'s; tagli pause:',[(round(a,1),round(b-a,1)) for a,b in cuts],flush=True)
if __name__=='__main__':
    keys=sys.argv[1:] or KEYS
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pgw=br.new_page(viewport={'width':1920,'height':1080})
        for k in keys:
            if os.path.exists(f'{OUT}/prof_{k}.json') and not os.environ.get('RIFAI'): continue
            fai(k,pgw)
        br.close()
