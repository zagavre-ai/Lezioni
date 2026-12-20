# -*- coding: utf-8 -*-
import sys, json, re
sys.path.insert(0,'/home/user/lav/src')
import voices, schermi, contenuto as c
L='/home/user/lav/'
FIX=[(r'\b[Pp]ot[la]+[ck]h?\b|\b[Pp]otalac\b|\b[Pp]otlak\b|\b[Pp]otlach\b|\b[Pp]otlack\b|\b[Pp]otlác\b','potlàc'),
 (r'\bM[ou]+ss?\b|\bMons\b|\bMouss\b|\bMoss\b','Mauss'),(r'\b[Cc]ula\b|\b[Kk]ula\b','kula'),(r'\bTrobry?and\b','Trobriand'),
 (r'\bSalins\b','Sahlins'),(r'\bPolani\b|\bCarpolani\b','Polanyi'),(r'\bIvan Sprichard\b|\bEvan[s]? Pritchard\b','Evans-Pritchard'),
 (r'\bBoss\b|\bboss\b','Boas'),(r'\bKiev Don\b|\bchiefdomi\b|\bKievdom\b','chiefdom'),(r'\bLatuc?he\b','Latouche'),(r'\bFirth\b','Firth'),
 (r'\bholistico\b','olistico'),(r'\bbig man\b','big man'),(r'\bBronislav\b','Bronislaw'),(r'\bMalinowsky\b','Malinowski'),(r'\bImbedid\b','embedded'),
 (r'\bHutu\b|\bUtu\b','hutu'),(r'\bTuzzi\b','tutsi'),(r'\bbuon vivir\b','buen vivir')]
JUNK={'mm','um','might','we need.','kreší to ozbiljnu.','mm.','um.'}
def clean(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return t.strip()
def blocks(words,maxc=40):
    """words [(t,parola)] -> [(t0,t1,testo)] blocchi 2 righe x maxc"""
    out=[];cur=[];
    for i,(t,w) in enumerate(words):
        cur.append((t,w)); txt=' '.join(x for _,x in cur)
        last=(i==len(words)-1); nxt=words[i+1][0] if not last else t+0.6
        if len(txt)>=maxc*2-12 or (len(txt)>=maxc and re.search(r'[.;:?!,]$',w)) or last or nxt-t>0.9 and len(txt)>20:
            out.append([cur[0][0],min(nxt,cur[-1][0]+2.5),txt]); cur=[]
    return out
def fmt(t): h=int(t//3600);m=int(t%3600//60);s=t%60; return '%02d:%02d:%06.3f'%(h,m,s)
def wrap2(t,maxc=40):
    if len(t)<=maxc: return t
    w=t.split(); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); sc=max(len(a),len(b))
        if best is None or sc<best[0]: best=(sc,a,b)
    return best[1]+'\n'+best[2]
def main(tl_path,out):
    tl={n:(t,d) for n,t,d in json.load(open(tl_path))}
    cues=[]
    T=json.load(open(L+'trasc.json')); T=T if isinstance(T,list) else T['segmenti']
    pieces={'P0':(0.0,72.2)}
    for k in range(1,6): pieces['P%d'%k]=schermi.PEZZI['P%d'%k][:2]
    for pk,(s,e) in pieces.items():
        t0=tl[pk][0]
        for seg in T:
            if seg['fine']<s or seg['inizio']>e: continue
            txt=clean(seg['testo'])
            if txt.lower() in JUNK or len(txt.split())<2: continue
            W=[(p[0],p[1]) for p in voices.merge(seg['parole']) if s<=p[0]<=e]
            if not W: continue
            # parole corrette: sostituisco il testo parola per parola con la versione pulita
            cw=clean(' '.join(w for _,w in W)).split()
            if len(cw)!=len(W): W=[(W[min(len(W)-1,int(i*len(W)/len(cw)))][0],x) for i,x in enumerate(cw)]
            else: W=[(W[i][0],cw[i]) for i in range(len(W))]
            for a,b,txt2 in blocks(W): cues.append((t0+a-s,t0+b-s,wrap2(txt2)))
    # Kore
    def kore(piece,name,off):
        v=voices.info(name); t0=tl[piece][0]; L_=v['lines']
        for i,l in enumerate(L_):
            a=v['starts'][i]; b=v['starts'][i+1] if i+1<len(L_) else v['dur']
            W=l.split(); n=max(1,len(W)); step=(b-a-0.1)/n
            words=[(a+j*step,w) for j,w in enumerate(W)]
            for x0,x1,tx in blocks(words): cues.append((t0+off+x0,t0+off+min(x1,b),wrap2(tx)))
    kore('copertina','COPERTINA',0.7)
    for k in range(1,6):
        kore(f'approf{k}',f'A{k}',1.0); kore(f'pillola{k}',f'P{k}',2.0)
    for mk in c.MAPPE: kore('mappa_'+mk,'M_'+mk,1.0)
    kore('glossario','GLOSS',1.0); kore('ripasso','RIPASSO',1.0); kore('verifica','VERIFICA',1.4); kore('compiti','COMPITI',0.8)
    cues.sort()
    fixed=[]
    for i,(a,b,t) in enumerate(cues):
        if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
        if b>a+0.2: fixed.append((a,b,t))
    open(out,'w',encoding='utf8').write('WEBVTT\n\n'+'\n'.join(f'{fmt(a)} --> {fmt(b)}\n{t}\n' for a,b,t in fixed))
    print(len(fixed),'cue')
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
