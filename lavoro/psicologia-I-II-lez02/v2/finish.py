import sys,json,re,os,subprocess
from build import *
FIX=[('Psologia','Psicologia'),('Finoas','Phineas'),('Titener','Titchener'),('Neisen','Neisser'),('Echner','Fechner'),('Francisco ','Franciscus '),('Vund','Wundt'),('Wound','Wundt'),('Wund','Wundt'),('Muller','Müller'),('Descarte ','Descartes '),('Locos','lógos'),('Logos','lógos'),('Psuche','psyché'),('HIP','H.I.P.'),('Wundtt','Wundt')]
def fixt(s):
    for a,b in FIX:s=re.sub(r'\b'+re.escape(a.strip())+(r'\b' if not a.endswith(' ') else r'\s'),b if not a.endswith(' ') else b,s)
    return s
def loadsegs(part):
    SEGS.clear();SEGS.extend(json.load(open(B+f'segs{part}.json')));return SEGS
def timeline(part):
    t=0;T=[]
    for s in SEGS:T.append([s['id'],round(t,3),round(s['dur'],3)]);t+=s['dur']
    json.dump(T,open(B+f'timeline_Parte{part}.json','w'));return T
def vtt(part,out):
    t0=0;cues=[]
    for s in SEGS:
        if s['kind']=='doc':
            a,b=s['src'];iv=intervals(a,b);m,Tt=mapper(iv)
            ws=[(m(t)+t0,w) for t,w in W if a-0.01<=t<b-0.01]
            cur=[];st=None
            def flush(end):
                nonlocal cur,st
                if not cur:return
                txt=fixt(' '.join(cur));
                words=txt.split();l1=[];n=0
                for w in words:
                    if n+len(w)>42 and l1 and True:break
                    l1.append(w);n+=len(w)+1
                rest=words[len(l1):];txt=' '.join(l1)+('\n'+' '.join(rest) if rest else '')
                cues.append((st,max(end,st+1.0),txt));cur=[];st=None
            for i,(t,w) in enumerate(ws):
                if st is None:st=t
                cur.append(w);nxt=ws[i+1][0] if i+1<len(ws) else None
                L=len(' '.join(cur))
                if nxt is None or (nxt-t>0.9 and L>18) or L>76 or (w[-1] in '.?!' and t-st>1.6) or (w[-1]==',' and L>55):flush(min(t+0.6,nxt-0.05) if nxt else t+0.6)
        t0+=s['dur']
    def f(x):return '%02d:%02d:%06.3f'%(int(x//3600),int(x%3600//60),x%60)
    with open(out,'w') as fo:
        fo.write('WEBVTT\n\n')
        for i,(a,b,t) in enumerate(cues):fo.write(f'{i+1}\n{f(a)} --> {f(b)}\n{t}\n\n')
    return len(cues)
def tabella(part):
    rows=[];t0=0
    for s in SEGS:
        if s['kind']=='doc':
            a,b=s['src'];iv=intervals(a,b);m,Tt=mapper(iv)
            i=next(k for k,(t,w) in enumerate(W) if t>=a-0.01);j=max(k for k,(t,w) in enumerate(W) if t<b-0.01)
            fin=' '.join(w for _,w in W[max(i,j-7):j+1])
            rows.append((s['id'],t0,' '.join(w for _,w in W[i:i+6]),t0+s['dur'],fin,'sì' if fin.rstrip()[-1] in '.?!' else 'DA CONTROLLARE'))
        t0+=s['dur']
    mm=lambda t:f'{int(t//60)}:{int(t%60):02d}'
    return '| Pezzo | Inizio | Prime parole | Fine | Ultime parole | Frase finita |\n|---|---|---|---|---|---|\n'+'\n'.join(f'| {a} | {mm(b)} | {c}… | {mm(d)} | …{fixt(e)} | {g} |' for a,b,c,d,e,g in rows)
if __name__=='__main__':
    part=int(sys.argv[1]);loadsegs(part);T=timeline(part)
    print(len(T),sum(s['dur'] for s in SEGS)/60)
    print(tabella(part))
