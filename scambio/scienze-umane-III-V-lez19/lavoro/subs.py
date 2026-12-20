import sys,json,re
sys.path.insert(0,'/home/user/work/build')
from lesson import *
FIX=[(r"\bGian Locke\b","John Locke"),(r"\bTaguiff\b","Taguieff"),(r"\bPierre André\b","Pierre-André"),(r"\bTayff\b","Tajfel"),(r"\bMarco Mix\b","Malcolm X"),(r"\bMal(c|k)olm X\b","Malcolm X"),
 (r"\bLinterkulturalismo\b","L'interculturalismo"),(r"\bburka\b","burqa"),(r"\bVersali\b","Versailles"),(r"\bCincento\b","Cinquecento"),(r"\bmedientali\b","mediorientali"),(r"\bLuther King\b","Luther King"),(r"\bBlack is Beautiful\b","Black is beautiful"),
 (r"\bmonodopera\b","manodopera"),(r"\bpre-luministi\b","preilluministi"),(r"\bluministi\b","illuministi"),(r"\billuminismo\b","Illuminismo"),(r"\bmulticulturalism\b","multiculturalismo")]
def clean(t):
    t=re.sub(r'[\u0400-\u04FF]+[^.]*','',t).strip()
    for a,b in FIX: t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return '%02d:%02d:%06.3f'%(h,m,s)
def chunks(text,t0,t1,maxc=80):
    ws=text.split(); out=[];cur=[]
    for w in ws:
        if len(' '.join(cur+[w]))>maxc and cur: out.append(' '.join(cur));cur=[w]
        else: cur.append(w)
    if cur: out.append(' '.join(cur))
    tot=sum(len(c) for c in out); res=[];t=t0
    for c in out:
        d=(t1-t0)*len(c)/tot; res.append((t,t+d,c)); t+=d
    return res
def wrap2(c):
    if len(c)<=42: return c
    m=len(c)//2; i=c.rfind(' ',0,m+8); i=i if i>0 else c.find(' ')
    return c[:i]+'\n'+c[i+1:]
def build(TL,out):
    cues=[]; T={n:(t,d) for n,t,d in TL}
    # prof
    jobs=[('I',0.45,10.2)]+[(f'L{k}',a['t0'],a['t1']) for k,a in enumerate(ARG,1)]
    for n,t0,t1 in jobs:
        st=T[n][0]; iv=Intervals(t0,t1,SEGS,cuts=CUTS if n!='I' else ())
        for g in SEGS:
            if g['inizio']<t0-0.05 or g['fine']>t1+0.5: continue
            if any(g['inizio']>=ca-0.05 and g['fine']<=cb+0.05 for ca,cb in (CUTS if n!='I' else ())): continue
            tx=clean(g['testo'])
            if len(tx)<4 or tx.lower().strip('. ') in ('okay','mm','hm','uh','say','eight','condition'): continue
            a=st+LEAD+iv.out(g['inizio']); b=st+LEAD+iv.out(g['fine'])
            cues+=chunks(tx,a,max(b,a+0.8))
    offs={'C':LEAD,'A1':LEAD,'A2':LEAD,'A3':LEAD,'A4':LEAD,'M1':LEAD,'M2':LEAD,'M3':LEAD,'M4':LEAD,'P1':3.0,'P2':3.0,'P3':3.0,'P4':3.0,'G':LEAD,'R':LEAD,'MF':LEAD,'V':3.9,'KC':LEAD}
    vn={'C':'BENVENUTO','G':'GLOSSARIO','R':'RIPASSO_FINALE','MF':'MAPPA_FINALE','V':'VERIFICA','KC':'COMPITI'}
    for n,o in offs.items():
        name=vn.get(n) or (f'A{n[1]}_APPROF' if n[0]=='A' else f'M{n[1]}_MAPPA' if n[0]=='M' else f'P{n[1]}_PILLOLA')
        v=Voice(name); st=T[n][0]+o
        sents=re.split(r'(?<=[.!?:])\s+',v.text.strip()); pos=[]
        for s in sents:
            try: pos.append(v.at(' '.join(s.split()[:3])))
            except Exception: pos.append(None)
        for i,s in enumerate(sents):
            if pos[i] is None: continue
            nxt=next((p for p in pos[i+1:] if p is not None),v.dur)
            cues+=chunks(s,st+pos[i],st+max(nxt-0.05,pos[i]+0.8))
    cues.sort()
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for i,(a,b,c) in enumerate(cues,1):
            f.write(f'{ts(a)} --> {ts(b)}\n{wrap2(c)}\n\n')
    return len(cues)
if __name__=='__main__':
    TL=json.load(open(sys.argv[1])); print(build(TL,sys.argv[2]))
