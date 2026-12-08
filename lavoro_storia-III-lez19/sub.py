# sottotitoli .vtt del docente, nei tempi del video finale, con termini corretti dal materiale del docente
import json,re,sys
sys.path.insert(0,'.')
from teacher import RANGES,keep,omap_fn,segs
CORR=[(r'\bVes?t?pali[ae]\b','Vestfalia'),(r'\bVespalia\b','Vestfalia'),(r'\bVesfalia\b','Vestfalia'),(r'\bWest ?fal\w*','Vestfalia'),(r'\bRichel\w*','Richelieu'),(r'\bMazzar\w*','Mazzarino'),(r'\bManzanino\b','Mazzarino'),(r'\bpolette\b|\bpaulett?e\b|\bpo\W?lette\b','paulette'),(r'\bugon\w*','ugonotti'),(r'\bRoc[hc]elle\b|\bLa Rochel\w*','La Rochelle'),(r'\bEnrico Guardo\b|\bErico IV\b','Enrico IV'),(r'\bgoverni\b(?= di Richelieu)','governo'),(r'\bFronda\b','Fronda'),(r'\bmoriscos\b|\bmoreschi\b','moriscos'),(r'\bvalidos\b','validos'),(r'\bRocroy\b|\bRocroì\b','Rocroi'),(r'\bWallenstain\b|\bValenstein\b','Wallenstein'),(r'\bMasaniello\b|\bMasanielo\b','Masaniello'),(r'\bdiciessette\b','diciassettesimo'),(r'\bborghazia\b','borghesia'),(r'\bbancherott\w*','bancarotte'),(r'\bTilli\b','Tilly')]
def fix(t):
    for a,b in CORR: t=re.sub(a,b,t,flags=re.I if 'Fronda' not in a else 0)
    return t
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60; return '%02d:%02d:%06.3f'%(h,m,s)
def vtt(timeline,mappa,out):
    """timeline: [[nome,inizio,durata]]; mappa: nome_timeline -> nome range docente"""
    cues=[]
    for n,t0,d in timeline:
        r=mappa.get(n)
        if not r: continue
        a,b=RANGES[r]; iv=keep(a,b); f=omap_fn(iv)
        for s in segs:
            if s['inizio']>=a and s['fine']<=b+0.2:
                txt=fix(s['testo'].strip())
                if len(txt)<2: continue
                x0=t0+f(max(s['inizio'],a)); x1=t0+f(min(s['fine'],b))
                if x1-x0<0.3: continue
                # righe da max 42 caratteri
                w=txt.split(); L=[];cur=''
                for p in w:
                    if len(cur)+len(p)+1>42: L.append(cur);cur=p
                    else: cur=(cur+' '+p).strip()
                if cur: L.append(cur)
                for k in range(0,len(L),2): cues.append((x0+(x1-x0)*k/len(L),x0+(x1-x0)*min(len(L),k+2)/len(L),'\n'.join(L[k:k+2])))
    with open(out,'w') as o:
        o.write('WEBVTT\n\n')
        for i,(a,b,t) in enumerate(cues): o.write(f'{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
    return len(cues)
