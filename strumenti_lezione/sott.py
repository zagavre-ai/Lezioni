import sys;sys.path.insert(0,'/tmp/claude-0/w/build')
from lez2 import *
import json
P=json.load(open(B+'/piano.json'));start={n:t for n,t,d in P['tl']}
# scene-> nome prof
COR=[(r'The Econugi Rachel Steffen Kaplan','Rachel e Stephen Kaplan'),(r'(?i)pro[sz]c?h?[iy]?ans?k[iy]',"Proshansky"),(r'(?i)pro[sz]yansky|prociansky|proszanski',"Proshansky"),(r'(?i)hittl?sson|ettelson|ittelson',"Ittelson"),(r'(?i)edward levin|edward lewin',"Edward Lewin"),(r'(?i)\bgestalt\b',"Gestalt"),(r'(?i)brundland',"Brundtland"),(r'(?i)masul',"Maslow"),(r'(?i)carosello',"Carosello"),(r'(?i)shinriu yoku',"Shinrin-yoku"),(r'(?i)\bhumboldt\b',"Humboldt"),(r'(?i)latouche',"Latouche"),(r'(?i)pacific trash vortex',"Pacific Trash Vortex"),(r'\bRAI\b',"Rai")]
FILL={'yeah.','um','u','yeah','card.'}
def corr(t):
    for a,b in COR:t=re.sub(a,b,t)
    return t.strip()
cues=[]
def blocchi(words):
    out=[];cur=[]
    for t,w in words:
        cur.append((t,w))
        txt=' '.join(x for _,x in cur)
        if len(txt)>=70 or (w.endswith(('.','?','!')) and len(txt)>25) or (w.endswith(',') and len(txt)>55):
            out.append(cur);cur=[]
    if cur:out.append(cur)
    return out
def fmt(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return '%02d:%02d:%06.3f'%(h,m,s)
def lines2(txt):
    if len(txt)<=42:return txt
    w=txt.split();best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]);sc=abs(len(a)-len(b))
        if best is None or sc<best[0]:best=(sc,a,b)
    return best[1]+'\n'+best[2]
tr=json.load(open('/tmp/claude-0/w/t/tr.json'))
for n,pref,d,aud in P['scene']:
    if n in ATOMI:
        t0=start[n]+LEAD;atoms=ATOMI[n]['atomi']
        for s in tr:
            if s['testo'].strip().lower() in FILL:continue
            ws=[]
            for t,p in s['parole']:
                if any(a<=t<=b for a,b in atoms):ws.append((t,p))
            if not ws:continue
            # parole intere
            words=[];cur=''
            for t,p in ws:
                if p.startswith(' ') or not words:
                    words.append([t,p.strip()])
                else:words[-1][1]+=p
            words=[(t+0 if False else t,w) for t,w in words if w]
            words=[(t,w) for t,w in words if w not in ('.',',','?')] if False else words
            for bl in blocchi(words):
                a=t0+ptime(n,bl[0][0]);b=t0+ptime(n,bl[-1][0])+0.6
                cues.append((a,b,lines2(corr(' '.join(w for _,w in bl)))))
    for name,ta in aud:
        fr,dd=frasi_tempi(name);sent=[f for f in re.split(r'(?<=[.?!])\s+',TESTI[name]) if f]
        for i,f in enumerate(sent):
            a=start[n]+ta+fr[i];b=start[n]+ta+(fr[i+1] if i+1<len(fr) else dd)-0.05
            ws=f.split();ch=[];cu=''
            for w in ws:
                if len(cu)+len(w)+1>80 and cu:ch.append(cu);cu=w
                else:cu=(cu+' '+w).strip()
            if cu:ch.append(cu)
            tot=sum(len(c) for c in ch);x=a
            for c in ch:
                y=x+(b-a)*len(c)/tot;cues.append((x,y,lines2(c)));x=y
cues.sort()
# niente sovrapposizioni
fixed=[]
for i,(a,b,t) in enumerate(cues):
    if i+1<len(cues) and b>cues[i+1][0]:b=cues[i+1][0]-0.01
    if b>a+0.2:fixed.append((a,b,t))
with open(sys.argv[1],'w') as f:
    f.write('WEBVTT\n\n')
    for a,b,t in fixed:f.write(f'{fmt(a)} --> {fmt(b)}\n{t}\n\n')
print(len(fixed),'blocchi')
