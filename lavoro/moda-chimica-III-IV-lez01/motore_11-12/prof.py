import sys; sys.path.insert(0,'/tmp/w/build')
from content import *
sys.path.insert(0,'/home/user/Lezioni/kit/tools')
import taglio
TONDO=dict(x=779,y=406,w=62)
def risolvi(p):
    t0=p['t0']; t1=p['t1']
    if t0 is None: t0=tf(*p['t0key'])-0.3
    else: t0=t0-0.3
    if t1 is None: t1=tf(*p['t1key'])-0.1
    else: t1=t1+0.35
    return t0,t1
def piano(t0,t1,soglia=1.2,resta=0.6):
    cuts=[]
    for a,b in zip(SEGS,SEGS[1:]):
        g=b['inizio']-a['fine']; tx=a['testo'].rstrip()
        if g>soglia and tx[-1:] in '.?!' and not tx.endswith('...') and t0<a['fine'] and b['inizio']<t1:
            tolti=g-resta; mid=a['fine']+g/2
            cuts.append((round(mid-tolti/2,3),round(mid+tolti/2,3)))
    keep=[];cur=t0
    for c0,c1 in cuts: keep.append((cur,c0)); cur=c1
    keep.append((cur,t1)); return keep
def nuovo(t,keep):
    acc=0.0
    for a,b in keep:
        if t<=a: return acc
        if t<b: return acc+(t-a)
        acc+=b-a
    return acc
def clip(pid,pag0,r,gain=-2.3,pos=(1586,150),dim=128):
    p=PEZZI[pid]; t0,t1=risolvi(p); keep=piano(t0,t1); tot=sum(b-a for a,b in keep)
    os.makedirs(f'{W}/p/{pid}',exist_ok=True); stati=[]; pag=pag0
    for si,(tit,kw,cards) in enumerate(p['slides']):
        k=(f'0{p["arg"]} · {ARGT[p["arg"]]}' if p['arg'] else 'INTRODUZIONE').upper()
        for ci,(tx,t) in enumerate(cards):
            f=f'{W}/p/{pid}/s{si}_{ci}.png'
            r.png(slide(k,tit,[c[0] for c in cards],on=ci,kw=kw,pag=pag),f); stati.append((max(t,t0) if ci or si else t0,f))
        pag+=1
    ts=[nuovo(t,keep) for t,_ in stati]+[tot]
    lst=f'{W}/p/{pid}.lst'
    with open(lst,'w') as f:
        for i,(_,pn) in enumerate(stati): f.write(f"file '{pn}'\nduration {max(ts[i+1]-ts[i],0.04):.3f}\n")
        f.write(f"file '{stati[-1][1]}'\n")
    n=len(keep); fv='';fa=''
    for i,(a,b) in enumerate(keep):
        fv+=f'[1:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];'
        fa+=f'[2:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0,b-a-0.02):.3f}:d=0.02[a{i}];'
    fv+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[vv];'
    fa+=''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,alimiter=limit=0.84:level=disabled[aa];'
    fc=(fv+fa+f"[vv]format=rgba[tv];[3:v]format=gray[m];[tv][m]alphamerge[tc];[0:v]format=yuv420p[bg];[bg][tc]overlay={pos[0]}:{pos[1]}:format=auto,format=yuv420p[o]")
    out=f'{W}/p/{pid}.mp4'
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',W+'/tondo.mp4','-i',W+'/prof_audio.wav','-i',W+'/mask128.png','-filter_complex',fc,'-map','[o]','-map','[aa]','-t',f'{tot:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k','-ar','48000',out])
    return out,tot,keep,t0,t1,pag
ARGT={0:'Introduzione',1:'Classificazione delle fibre',2:'Struttura chimica delle fibre',3:'Proprietà delle fibre',4:'Saggi chimici',5:'Etichettatura dei prodotti tessili'}
if __name__=='__main__':
    ids=sys.argv[1:]
    with Rend() as r:
        pag=1; info={}
        for pid in ['A0','A1','A2a','A2b','A3','A4','A5a','A5b','A5c']:
            if pid in ids or not ids:
                o,tot,keep,t0,t1,pag=clip(pid,pag,r); info[pid]=dict(durata=tot,t0=t0,t1=t1,keep=keep); print(pid,round(tot,1),len(keep),flush=True)
            else: pag+=len(PEZZI[pid]['slides'])
        json.dump(info,open(f'{W}/p/info_{"_".join(ids) or "all"}.json','w'))
