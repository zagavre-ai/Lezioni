import json,re,sys
sys.path.insert(0,'.')
from vt import sentences
segs=json.load(open('../segs.json'));cuts=json.load(open('cuts.json'))['cuts']
CS,CE=json.load(open('bnd_clean.json'))
def cl(t):
    r=t
    for a,b in cuts:
        if t>=b: r-=(b-a)
        elif t>a: r-=(t-a)
    return r
tl={n:(s,d) for n,s,d in json.load(open('asm/timeline_pezzi.json'))['pezzi']}
REP=[(r'\b(conte|compte|cont)\b','Comte'),(r'\bmarx\b','Marx'),(r'\bdurk\w*|\bdurca\w*','Durkheim'),(r'\bleba\b|\bveber\b','Weber'),(r'\btroel\w*|\btroll\w*','Troeltsch'),(r'\bberger\b','Berger'),(r'\bl[au]ckm\w*|\blukem\w*','Luckmann'),(r'\bferrarotti\b','Ferrarotti'),(r'\by?amish\b','Amish'),(r'\bcalvinismo\b','calvinismo')]
def fix(t):
    t=' '.join(t.split())
    for a,b in REP: t=re.sub(a,b,t,flags=re.I)
    return t[:1].upper()+t[1:] if t else t
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h:02d}:{m:02d}:{s:06.3f}'
cues=[]
def add(a,b,txt):
    w=txt.split();lines=[];cur=''
    for x in w:
        if len(cur)+len(x)+1>42 and cur: lines.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    lines.append(cur)
    blocks=[lines[i:i+2] for i in range(0,len(lines),2)]
    tot=sum(len(' '.join(b)) for b in blocks);t=a
    for b in blocks:
        d=(b_:=(b-a if False else 0))
        L=len(' '.join(b));dd=(globals()['_b']-a)*L/tot;cues.append((t,t+dd,'\n'.join(b)));t+=dd
for n,(src0,src1) in {'CVP':(0,35.4),'N1':(36.14,344.97),'N2':(346.57,958.49),'N3':(960.04,1475.1),'N4':(1477.39,1868.4)}.items():
    s,d=tl[n];c0=cl(src0)
    for x in segs:
        if x['a']>=src0-0.1 and x['b']<=src1+0.2 and x['t'].strip():
            a=s+cl(x['a'])-c0;_b=s+cl(x['b'])-c0
            add(a,_b,fix(x['t']))
for n,vn,lead in [('CV','BENV',1.0)]+[(f'A{i}',f'A{i}_APPROF',1.5) for i in range(1,5)]+[(f'R{i}',f'P{i}_RIPASSO',1.2) for i in range(1,5)]+[('GL','GLOSSARIO',1.5),('RF','RIPASSO_FIN',1.0),('MAP','MAPPA',1.0),('VER','VERIFICA',1.0),('CP','COMPITI',1.0)]:
    if n not in tl: continue
    try: S,D=sentences(vn)
    except Exception: continue
    s=tl[n][0]
    for t,a,b in S: _b=s+lead+b;add(s+lead+a,_b,t)
cues.sort()
with open('/home/user/w/out/sottotitoli.vtt','w') as f:
    f.write('WEBVTT\n\n')
    for a,b,t in cues: f.write(f'{ts(a)} --> {ts(b)}\n{t}\n\n')
print(len(cues))
