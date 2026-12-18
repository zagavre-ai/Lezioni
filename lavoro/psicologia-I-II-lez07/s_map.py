# -*- coding: utf-8 -*-
from lib import *
from maps import *
from voci import V
from g import CSS,logo
import html as H
LEAD=0.8;TAIL=4.0+0.8   # voce parte a 0,8 s; mappa intera ferma 4 s + coda 0,8
def geom(n,k): x,y,w,h=n[k][:4];return x,y,w,h
def svg_edges(m,upto):
    n=m['nodi'];P=m['passi'];s='';rail=m.get('rail',{})
    sib={}
    for c,p,l in P:
        if p: sib.setdefault(p,[]).append((c,l))
    for i,(c,p,l) in enumerate(P[:upto+1]):
        if not p: continue
        cx,cy,cw,ch=geom(n,c);px,py,pw,ph=geom(n,p)
        if c in rail:
            rx=cx-45;y_c=cy+ch/2
            s+=f'<path d="M{rx},{py+ph} V{y_c} H{cx-4}" class="e"/>'
            # estende la guida fino al figlio
            continue
        x1=px+pw/2;y1=py+ph;x2=cx+cw/2;y2=cy
        # figli multipli con etichetta condivisa
        sl=sib[p];shared=any(lb for c0,lb in sl if lb) and any(not lb for c0,lb in sl) and l!='' and sl[0][0]==c
        ymid=y1+(y2-y1)*0.5
        if abs(x1-x2)<8: d=f'M{x1},{y1} V{y2-4}'
        else: d=f'M{x1},{y1} V{ymid} H{x2} V{y2-4}'
        s+=f'<path d="{d}" class="e"/>'
        if l:
            if shared: lx,ly=x1,(y1+ymid)/2
            else: lx,ly=(x2 if abs(x1-x2)>=8 else x1),(y2-52 if abs(x1-x2)>=8 else (y1+y2)/2)
            s+=f'<text x="{lx}" y="{ly+12}" text-anchor="middle" class="lb">{H.escape(l)}</text>'
    # guida verticale ai figli ad albero
    for c,p,l in P[:upto+1]:
        pass
    return s
def rails_extra(m,upto):
    n=m['nodi'];rail=m.get('rail',{});s=''
    seen={}
    for c,p,l in m['passi'][:upto+1]:
        if c in rail:
            cx,cy,cw,ch=geom(n,c);rx=cx-45;seen.setdefault(p,[]).append(cy+ch/2)
    for p,ys in seen.items():
        px,py,pw,ph=geom(n,p);first=n[[c for c,pp,l in m['passi'] if pp==p and c in rail][0]]
        rx=first[0]-45;s+=f'<path d="M{rx},{py+ph} V{max(ys)}" class="e"/>'
    return s
def map_html(key,upto,lit,final=False):
    m=M[key];n=m['nodi'];vis=[c for c,p,l in m['passi'][:upto+1]]
    body=''
    for c in vis:
        x,y,w,h,col,t,fs,bold=n[c];bg,bd=COL[col]
        if c==lit: bg='#FFE600'
        body+=f'<div class="nd" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border-color:{bd};font-size:{fs}px;font-weight:{800 if bold else 500};text-align:{"left" if "•" in t else "center"}">{t}</div>'
    leg=''.join(f'<span><i style="background:{COL[k][0]};border-color:{COL[k][1]}"></i>{t}</span>' for k,t in LEG)
    return f'''<html><head><meta charset="utf-8"><style>{CSS}
.nd{{position:absolute;border:5px solid;border-radius:20px;display:flex;align-items:center;justify-content:center;padding:10px 26px;line-height:1.22;color:#0B1530}}
.e{{fill:none;stroke:#0B1530;stroke-width:5;marker-end:url(#ar)}}
.lb{{font-family:Figtree;font-size:34px;font-weight:500;fill:#0B1530;paint-order:stroke;stroke:#fff;stroke-width:10px}}
.mt{{position:absolute;left:60px;top:62px;font-family:'Bricolage Grotesque';font-weight:800;font-size:50px;color:#2060AF;white-space:nowrap}}
.lg{{position:absolute;right:60px;top:24px;font-size:23px;font-weight:600;display:flex;gap:22px}}
.lg i{{display:inline-block;width:26px;height:20px;border:3px solid;border-radius:6px;margin-right:8px;vertical-align:-3px}}
.mk{{position:absolute;left:60px;top:26px;font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF}}
.ft2{{position:absolute;left:60px;top:1040px;font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF}}
li{{}}
</style></head><body style="background:#fff"><div class="mk">MAPPA DEL PROFESSORE</div><div class="lg">{leg}</div><div class="mt">{m["titolo"]}</div>
<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><defs><marker id="ar" markerWidth="24" markerHeight="24" refX="20" refY="12" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,2 L22,12 L0,22 z" fill="#0B1530"/></marker></defs>{svg_edges(m,upto)}{rails_extra(m,upto)}</svg>
{body}<div class="ft2">PSICOLOGIA</div></body></html>'''
def build(key,tag=None):
    m=M[key];text=V[key];wav,d,words,real=voice(key,text);steps=m['passi']
    T=find_times(words,m['voce_passi'],d);T=[t+LEAD for t in T]
    total=LEAD+d+TAIL;NF=frames(total)
    jobs=[];files=[]
    for k in range(len(steps)):
        p=f'{W}/png/mp_{key}_{k}.png';jobs.append({'html':f'{W}/g/h/mp_{key}_{k}.html','png':p});open(jobs[-1]['html'],'w').write(map_html(key,k,steps[k][0]));files.append(p)
    pf=f'{W}/png/mp_{key}_fin.png';jobs.append({'html':f'{W}/g/h/mp_{key}_fin.html','png':pf});open(jobs[-1]['html'],'w').write(map_html(key,len(steps)-1,None))
    render(jobs)
    kf=[(0,f'{W}/png/mp_{key}_blank.png',0)]
    # stato vuoto (solo titolo e legenda)
    pb=f'{W}/png/mp_{key}_blank.png';open(f'{W}/g/h/mp_{key}_blank.html','w').write(map_html(key,-1,None));render([{'html':f'{W}/g/h/mp_{key}_blank.html','png':pb}])
    kf=[(0,pb,0)]
    for k,t in enumerate(T): kf.append((t,files[k],6))
    tend=LEAD+d+0.2;kf.append((tend,pf,8))   # fine voce: tutta la mappa, resta 4 s
    seq_list(kf,NF,f'{W}/au/{key}_seq.txt')
    au=f'{W}/au/{key}.wav';mix([(wav,LEAD,0)],total,au)
    scene_white(key,f'{W}/au/{key}_seq.txt',au,NF);print(key,round(total,1),'s',real)
if __name__=='__main__':
    for k in sys.argv[1:]: build(k)
