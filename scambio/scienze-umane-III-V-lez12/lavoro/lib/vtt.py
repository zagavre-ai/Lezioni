import sys,json,re;sys.path.insert(0,'/home/user/w/lib')
from plan import *
from inserts import VT,sentences,sent_times,TX,tokens
OUT='/home/user/w/out/'
tl={n:(s,d) for n,s,d in json.load(open(OUT+'timeline_Parte1.json'))}
plan={p['name']:p for p in json.load(open(WK+'plan_prof.json'))}
W=words()
FIX=[(r'\bSummer\b','Sumner'),(r'\bSumner\b','Sumner'),(r'\b[Mm]or(?:se|s|e)\b','mores'),(r'\b[Ss]tate ways\b','stateways'),(r'\b[Ss]tateways\b','stateways'),(r'\b[Ff]olk ?ways\b','folkways'),(r'\b[Ff]olk folla\b','folkways'),(r'\bmete\b','mète'),(r'\bMerton\b','Merton'),(r'\bLemmet\b','Lemert'),(r'\bLamert\b','Lemert'),(r'\bBaker\b','Becker'),(r'\bGoffman\b','Goffman'),(r'\bLabed Theory\b','labeling theory'),(r'\bIrving Goffman\b','Erving Goffman')]
def fix(t):
    for a,b in FIX:t=re.sub(a,b,t)
    return t
def src2out(name,ts):
    p=plan[name];off=0.0;s0=tl[name][0]
    for x,y,_ in p['segs']:
        if x-1e-6<=ts<y:return s0+off+(ts-x)
        off+=y-x
    return None
cues=[]
for name in plan:
    p=plan[name];lo=p['segs'][0][0];hi=p['segs'][-1][1]
    ws=[(t,w) for t,w in W if lo<=t<hi]
    cur=[];start=None
    def flush(end):
        global cur,start
        if cur:
            txt=fix(' '.join(w for _,w in cur));
            o0=src2out(name,start);o1=src2out(name,min(end,hi-0.01))
            if o0 is not None and o1 is not None and o1>o0:cues.append((o0,max(o1,o0+0.8),txt))
        cur=[];start=None
    for i,(t,w) in enumerate(ws):
        if start is None:start=t
        cur.append((t,w))
        nxt=ws[i+1][0] if i+1<len(ws) else hi
        txt=' '.join(x for _,x in cur)
        if (len(txt)>=70 and (w.endswith(('.','?',',',';',':')) or nxt-t>0.6)) or len(txt)>=100 or w.endswith(('.','?','!')) and len(txt)>=35 or nxt-t>1.2:
            flush(t+0.5)
    flush(ws[-1][0]+0.8 if ws else hi)
# kore pieces
for name,key,t0 in [('C0','A0_BENVENUTO',.8),('G','G_GLOSSARIO',.8),('RF','G_RIPASSO_FINALE',.8),('Z','Z_COMPITI',.6),('MF','G_MAPPE_FINALE',.8)]+[('A%d'%n,'A%d_APPROF'%n,.8) for n in range(1,7)]+[('R%d'%n,'A%d_RIPASSO'%n,1.3) for n in range(1,7)]+[('M%d'%n,'A%d_MAPPA'%n,1.0) for n in range(1,7)]:
    vt=VT(key);ss=sentences(TX[key]);st=sent_times(vt,ss);s0=tl[name][0]
    for i,s in enumerate(ss):
        a=s0+t0+st[i];b=s0+t0+(st[i+1] if i+1<len(ss) else vt.dur)
        for ch in re.findall(r'.{1,90}(?:\s|$)',s) if len(s)>95 else [s]:
            pass
        cues.append((a,max(b-0.05,a+1.0),s if len(s)<=95 else s))
cues.sort()
def ts(x):h=int(x//3600);m=int(x%3600//60);return '%02d:%02d:%06.3f'%(h,m,x%60)
def wrapc(t):
    ws=t.split();l1='';l2=''
    for w in ws:
        if len(l1)+len(w)<=42 and not l2:l1+=(' ' if l1 else '')+w
        else:l2+=(' ' if l2 else '')+w
    return l1+('\n'+l2 if l2 else '')
with open(OUT+'Scienze_umane_Lez12_Parte1_1080p.vtt','w') as f:
    f.write('WEBVTT\n\n')
    for i,(a,b,t) in enumerate(cues):
        if len(t)>84:  # split long
            ws=t.split();h=len(ws)//2;parts=[' '.join(ws[:h]),' '.join(ws[h:])];d=(b-a)/2
            for k,pt in enumerate(parts):f.write(f'{ts(a+k*d)} --> {ts(a+(k+1)*d)}\n{wrapc(pt)}\n\n')
        else:f.write(f'{ts(a)} --> {ts(b)}\n{wrapc(t)}\n\n')
print(len(cues))
