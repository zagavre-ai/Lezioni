import sys,json,re,difflib
sys.path.insert(0,'/home/user/work/build')
import prod, parte, contenuti as C
from voci import V
OUT=prod.OUT
def strip(h): return re.sub(r'<[^>]+>','',h).replace('&nbsp;',' ')
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60; return f'{h:02d}:{m:02d}:{s:06.3f}'
def chunks(words,times,end,maxc=80):
    out=[];cur=[];t0=None
    for w,t in zip(words,times):
        if t0 is None: t0=t
        cur.append(w); s=' '.join(cur)
        if len(s)>=maxc or (re.search(r'[.!?;:]$',w) and len(s)>=25): out.append([t0,s]); cur=[];t0=None
    if cur: out.append([t0,' '.join(cur)])
    res=[]
    for i,(t,s) in enumerate(out):
        nx=out[i+1][0] if i+1<len(out) else end
        res.append((t,min(nx-0.05,t+7),s))
    return res
def lines2(s):
    if len(s)<=42: return s
    mid=len(s)//2; k=s.rfind(' ',0,mid+8); k=k if k>10 else s.find(' ',mid)
    return s[:k]+'\n'+s[k+1:]
def voice_times(name):
    exp=V[name].split(); en=[prod.norm(w) for w in exp]
    if not prod.vox(name)[2]: return exp,[0.15+i*0.4 for i in range(len(exp))],prod.vox(name)[1]
    W=prod.asr_words(name); an=[w for _,w in W]
    idx=[i for i,w in enumerate(en) if w]; sm=difflib.SequenceMatcher(None,[en[i] for i in idx],an,autojunk=False)
    T=[None]*len(exp)
    for a,b,n in sm.get_matching_blocks():
        for k in range(n): T[idx[a+k]]=W[b+k][0]
    d=prod.vox(name)[1]; last=0.0
    for i in range(len(T)):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            nxt=T[j] if j<len(T) else d
            prv=T[i-1] if i>0 else 0.0
            n=j-i+1; T[i]=prv+(nxt-prv)*(1/n) if i>0 else max(0,nxt-0.3*(j-i))
    return exp,T,d
def build(parte_n,vtt_out):
    tl=json.load(open(f'{OUT}/timeline_Parte{parte_n}.json')); cues=[]
    scenes={n:(t,d) for n,t,d in tl}
    def kore(name,t0):
        exp,T,d=voice_times(name); 
        for a,b,s in chunks(exp,T,d): cues.append((t0+a,t0+b,s))
    for n,t,d in tl:
        if n in('A0','copertina'): kore('A0_BENVENUTO',t+2.0)
        elif re.fullmatch(r'A\d_(APPR\d?|INS)|B_SP\d',n): kore(n,t+2.4)
        elif n.endswith('_MAPPA'):
            kore(n[:2]+'_MAPPA' if n[0]=='A' else n,t+2.2)
        elif n.endswith('_PILLOLA'): kore(n,t+3.5)
        elif n=='GLOSS': kore('Z_GLOSSARIO',t+3.0)
        elif n=='RIP': kore('Z_RIPASSO',t+3.0)
        elif n=='GAL': kore('Z_MAPPE',t+2.0)
        elif n.startswith('Q') and n[1:].isdigit(): kore('Q_INTRO',t+1.2)
        elif n=='VERIFICA': kore('Z_VERIFICA',t+1.2)
        elif n=='COMPITI':
            p,dd,_=prod.vox('Z_COMPITI'); kore('Z_COMPITI',t+1.2); kore('Z_COMPITI_FINE',t+1.2+dd+0.6)
        elif re.fullmatch(r'(INTRO|A\d[abcd])',n):
            c=json.load(open(f'{OUT}/{n}.json'))['data']['cards']
            for i,x in enumerate(c):
                s=strip(x['html']); nx=c[i+1]['t'] if i+1<len(c) else d
                w=s.split(); end=min(nx,x['t']+len(s)/13.0)
                tt=[x['t']+(end-x['t'])*sum(len(k)+1 for k in w[:j])/len(s) for j in range(len(w))]
                for a,b,ss in chunks(w,tt,end): cues.append((t+a,t+b,ss))
    cues.sort(); fixed=[]
    for i,(a,b,s) in enumerate(cues):
        if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
        if b-a>=0.3: fixed.append((a,b,s))
    with open(vtt_out,'w') as f:
        f.write('WEBVTT\n\n')
        for a,b,s in fixed: f.write(f'{ts(a)} --> {ts(b)}\n{lines2(s)}\n\n')
    print(vtt_out,len(fixed))
if __name__=='__main__': build(int(sys.argv[1]),sys.argv[2])
