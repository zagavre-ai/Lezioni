# -*- coding: utf-8 -*-
import sys,os,json
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
import plan as P, slide as S
BR=1.0  # ponte iniziale
OUT=f'{LAV}/out'; os.makedirs(OUT,exist_ok=True); os.makedirs(f'{OUT}/png',exist_ok=True)
SRC=f'{LAV}/../mat/video.mp4'
def mask_png():
    from PIL import ImageDraw
    d=122; s=4; m=Image.new('L',(d*s,d*s),0); ImageDraw.Draw(m).ellipse((0,0,d*s-1,d*s-1),fill=255)
    m.resize((d,d),Image.LANCZOS).save(f'{OUT}/mask.png')
def build_filter(ks,total):
    n=len(ks); f=[]
    for k,(a,b) in enumerate(ks):
        f.append(f"[1:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{k}]")
        f.append(f"[1:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0,b-a-0.012):.3f}:d=0.012[a{k}]")
    f.append(''.join(f'[v{k}][a{k}]' for k in range(n))+f"concat=n={n}:v=1:a=1[sv][sa]")
    f.append("[sv]crop=58:58:781:408,scale=122:122:flags=lanczos,hqdn3d=2:2:3:3,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.05:saturation=1.06,format=yuva420p[c0]")
    f.append("[2:v]format=gray[m]")
    f.append("[c0][m]alphamerge[c1]")
    f.append(f"[c1]fade=t=in:st=0:d=0.25:alpha=1,setpts=PTS+{BR}/TB[cam]")
    f.append("[0:v][cam]overlay=x=1569:y=144:eof_action=pass:format=auto[vo]")
    f.append(f"[sa]highpass=f=70,afftdn=nr=6:nf=-45,adelay={int(BR*1000)}|{int(BR*1000)},apad=whole_dur={total:.3f},atrim=end={total:.3f}[sp]")
    f.append(f"[3:a]atrim=0:1.7,afade=t=out:st=1.0:d=0.7,volume=0.8,apad=whole_dur={total:.3f},atrim=end={total:.3f}[tr]")
    f.append("[sp][tr]amix=inputs=2:normalize=0:duration=longest[ao]")
    return ';'.join(f)
def render_prof(p,page0,sh,force=False):
    name=p['name']; mp4=f'{OUT}/{name}.mp4'; wav=f'{OUT}/{name}.wav'
    if os.path.exists(mp4+'.ok') and not force: return
    ks=p['keep']; speech=sum(b-a for a,b in ks); total=BR+speech
    arg=next((a for a in P.ARGS if a['id']==p.get('arg')),None)
    label=arg['label'] if arg else 'BEVANDE'; title=arg['titolo'] if arg else 'Bevande'
    units=p['units']; G=P.group(units) if units else []
    states=[]; 
    kw0=P.kw(units[0]) if units else (P.kw(P.ARGS[0]['u'][0]) if not arg else P.kw(arg['u'][0]))
    # stato iniziale (ponte): senza anello
    f=f'{OUT}/png/{name}_e.png'
    sh.png(S.slide_body(label,title,[],None,page0,kw0,ring=False),f); states.append((0.0,load(f)))
    texts={i:P.expand(i,P.U[i]['t']) for i in units}
    pg=page0
    pages=[]
    for k,g in enumerate(G):
        kws=P.kw(g[0])
        for m,i in enumerate(g):
            f=f'{OUT}/png/{name}_{k}_{m}.png'
            sh.png(S.slide_body(label,title,[texts[j] for j in g[:m+1]],m,pg,kws),f)
            t=BR+P.out_time(ks,P.CT[i]); 
            if k==0 and m==0: t=BR+0.1
            states.append((t,load(f)))
        # pagina per dispensa: tutte le card, nessuna accesa
        f=f'{OUT}/png/{name}_{k}_all.png'
        sh.png(S.slide_body(label,title,[texts[j] for j in g],None,pg,kws),f); pages.append(f); pg+=1
    if not G:
        f=f'{OUT}/png/{name}_0_0.png'
        sh.png(S.slide_body(label,title,[],None,page0,kw0),f); states.append((BR+0.1,load(f))); pages.append(f)
    # tempi crescenti
    st=[states[0]]
    for t,a in states[1:]:
        t=max(t,st[-1][0]+0.3); st.append((t,a))
    comp=Comp(st,total,xf=0.25,fade_in=0.35,fade_out=0.35)
    fc=build_filter(ks,total)
    run_piece(comp,mp4,extra_in=['-i',SRC,'-i',f'{OUT}/mask.png','-i',f'{KIT}/suoni/trans.wav'],filter_complex=fc,maps=['[vo]','[ao]'],aout=wav,log=f'{OUT}/{name}.log')
    json.dump(dict(pages=pages,total=total,page0=page0),open(f'{OUT}/{name}.json','w'))
    open(mp4+'.ok','w').write('1')
if __name__=='__main__':
    mask_png()
    plan,miss=P.assign()
    only=sys.argv[1:] 
    sh=Shot(); sh.css=S.CSS
    pg=1  # pagina 1 = copertina
    # numerazione globale: scorri il piano
    for p in plan:
        if p['kind']=='PROF':
            G=P.group(p['units']) if p['units'] else []
            npg=max(len(G),1) if p['name'] not in ('D0',) else 1
            p['page0']=pg; pg+=npg
            if p['name']!='D0' and (not only or p['name'] in only):
                print('render',p['name'],'pagina',p['page0'],flush=True); render_prof(p,p['page0'],sh,force=bool(only))
        else:
            p['page0']=pg; pg+=p['pages']
    json.dump([{k:v for k,v in p.items() if k not in('keep','units')} for p in plan],open(f'{OUT}/plan_pagine.json','w'),indent=1)
    sh.close()
