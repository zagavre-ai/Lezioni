import sys,os,json,re
sys.path.insert(0,'/home/user/work/build')
from schede import *
import schede
VOICE=sys.argv[1] if len(sys.argv)>1 else 'L8_COMPITI'
PZ=OUT+'/pz'
C=json.load(open(W+'/scambio/moda-tecnologie-III-lez08/compiti.json'))['esercizi']
TXT=[x['testo'].replace('2 100𝑔/𝑚','100 g/m²') for x in C]
FINALE="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
CSS2=BLU_CSS+'.cc{position:absolute;left:100px;right:100px;padding:14px 30px;border-radius:16px;border:3px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);color:#fff;font:400 30px/1.3 Fig;opacity:.55}.cc.on{opacity:1;border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.6);background:rgba(255,255,255,.16)}.cc b{font:700 30px FigB;color:#FFE600;margin-right:10px}'
def est_h(t): return (-(-len(t)//105))*39+34
def png(r,active,path):
    if active==len(TXT):
        body=f'<div class="t1" style="top:380px"><div class="lab">COMPITI</div><div class="big" style="font-size:84px;margin-top:20px">{esc(FINALE)}</div><span class="line"></span></div>'
        return r.shot(body,path,True,CSS2)
    body='<div class="t1" style="top:50px"><div class="lab">COMPITI</div></div>';y=120
    for i,t in enumerate(TXT):
        body+=f'<div class="cc{" on" if i==active else ""}" style="top:{y}px"><b>{i+1}.</b>{esc(t)}</div>';y+=est_h(t)+16
    assert y<1060,y
    return r.shot(body,path,True,CSS2)
def build(r,voice=VOICE,out=PZ+'/compiti.mp4'):
    # intro
    st=[(0,r.shot('<div class="t1" style="top:400px"><div class="lab">ADESSO TOCCA A TE</div><div class="big" style="margin-top:18px">Compiti</div><span class="line"></span></div>',OUT+'/sc/comp_intro.png',True,CSS2))]
    scheda(PZ+'/comp_intro.mp4',st,3.5,[(TRANS,0,-3),(SND+'/titolo.wav',0.4,-3)])
    vp=f'{VOX}/{voice}.wav';d=dur(vp);lead=1.0;tot=lead+d+1.5
    lines=TXT+[FINALE]
    tms=line_times_p(voice,lines)
    st=[(0,png(r,-1,OUT+'/sc/comp_x.png'))]+[(lead+tms[i],png(r,i,f'{OUT}/sc/comp_{i}.png')) for i in range(len(lines))]
    scheda(out,st,tot,[(TRANS,0,-3),(vox16(voice),lead,0)])
    return tms
TRANS=SND+'/trans.wav'
def line_times_p(voice,lines):
    a=json.load(open(f'{ASR}/{voice}.json'));ws=[]
    for s in a:
        cur=None
        for t,tok in s['parole']:
            if tok.startswith(' ') or cur is None:
                if cur:ws.append(cur)
                cur=[t,tok.strip()]
            else:cur[1]+=tok
        if cur:ws.append(cur)
    W_=[nz(w[1]) for w in ws];d=dur(f'{VOX}/{voice}.wav');res=[];c=0;tot=sum(len(l) for l in lines);cum=0
    for l in lines:
        k=[nz(x) for x in l.split()[:3]];f=None
        for j in range(c,len(ws)-2):
            if all(W_[j+q][:3]==k[q][:3] for q in range(3)):f=j;break
        if f is None:res.append(d*cum/tot);print('fallback riga',l[:30])
        else:res.append(max(0,ws[f][0]-0.15));c=f+3
        cum+=len(l)
    return res
if __name__=='__main__':
    with R() as r: print(build(r))
