import re, json, unicodedata, subprocess
txt=subprocess.run(['pdftotext','/work/lez05/Lezione.5.-.Made.in.Italy.pdf','-'],capture_output=True,text=True).stdout
txt=txt.replace('\x0c','\n')
lines=[l.strip() for l in txt.split('\n')]
# dopo l'intestazione
start=[i for i,l in enumerate(lines) if l.startswith('In questa lezione')][0]
body=' '.join(l for l in lines[start:] if l)
body=re.sub(r'\s+',' ',body)
# liste puntate: tengo insieme
body=re.sub(r'(certificazione:)\s*-\s*DOP \(([^)]*)\);\s*-\s*IGP \(([^)]*)\);\s*-\s*STG \(([^)]*)\)\.',r'\1 §DOP (\2); IGP (\3); STG (\4).',body)
body=re.sub(r'(certificazioni:)\s*-\s*DOP \(([^)]*)\);\s*-\s*IGP \(([^)]*)\);\s*-\s*STG \(([^)]*)\)\.',r'\1 §REP DOP (\2); IGP (\3); STG (\4).',body)
sent=re.split(r'(?<=[.:])\s+(?=[A-ZÈÀÌÒÙ"“\'«])',body)
sent=[s.strip() for s in sent if s.strip()]
REG=[("Valle d'Aosta",r"^La Valle d'Aosta"),("Piemonte",r'^Il Piemonte'),("Liguria",r'^In Liguria'),("Lombardia",r'^La Lombardia'),
("Trentino-Alto Adige",r'^Il Trentino'),("Veneto",r'^Il Veneto'),("Friuli-Venezia Giulia",r'^Il Friuli'),("Emilia-Romagna",r"^L'Emilia"),
("Toscana",r'^In Toscana'),("Umbria",r"^L'Umbria"),("Marche",r'^Nelle Marche'),("Lazio",r'^Il Lazio'),("Abruzzo",r"^L'Abruzzo"),("Molise",r'^Il Molise'),
("Campania",r'^La Campania'),("Puglia",r'^In Puglia'),("Basilicata",r'^La Basilicata'),("Calabria",r'^La Calabria'),("Sicilia",r'^La Sicilia'),("Sardegna",r'^Infine, la Sardegna')]
ARG={"Identità":1,"Valle d'Aosta":2,"Piemonte":2,"Liguria":2,"Lombardia":2,"Trentino-Alto Adige":3,"Veneto":3,"Friuli-Venezia Giulia":3,"Emilia-Romagna":3,
"Toscana":4,"Umbria":4,"Marche":4,"Lazio":4,"Abruzzo":5,"Molise":5,"Campania":5,"Puglia":5,"Basilicata":6,"Calabria":6,"Sicilia":6,"Sardegna":6}
out=[];reg="Identità"
for s in sent:
    for n,r in REG:
        if re.match(r,s): reg=n
    out.append({'reg':reg,'arg':ARG[reg],'testo':s})
# la Sardegna inizia a metà frase: "Infine, la Sardegna" è la frase 2 della Sicilia+Sardegna: ok
def norm(t):
    t=unicodedata.normalize('NFD',t.lower());t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return re.findall(r'[a-z0-9]+',t)
a=json.load(open('an.json'));S=json.load(open('/work/lez05/trasc.json'))
segw=[ [w for w in norm(x['testo']) if len(w)>=4] for x in S]
def stem(w):return w[:5]
def score(i,j):
    p=set(stem(w) for w in norm(out[i]['testo']) if len(w)>=4)
    q=set(stem(w) for w in segw[j])
    if not q:return 0
    return len(p&q)/ (len(q)**0.5*max(1,len(p))**0.5)
n,m=len(out),len(S)
import numpy as np
NEG=-1e9
# DP: assegna a ogni frase una finestra di segmenti [s_i,s_{i+1}) crescente
sc=np.zeros((n,m+1,m+1)) if False else None
cum=[ [0]*(m+1) for _ in range(n)]
for i in range(n):
    for j in range(m): cum[i][j+1]=cum[i][j]+score(i,j)
# best[i][s]= max total with sentence i starting at segment s
best=np.full((n+1,m+1),NEG);arg=np.zeros((n+1,m+1),int)
best[n][m]=0
for i in range(n-1,-1,-1):
    for s in range(m):
        b=NEG;bs=0
        for e in range(s+1,min(m,s+25)+1):   # finestra massimo 25 segmenti
            v=cum[i][e]-cum[i][s]-0.02*(e-s)+best[i+1][e]
            if v>b:b=v;bs=e
        best[i][s]=b;arg[i][s]=bs
s0=max(range(m),key=lambda s:best[0][s]) 
res=[];s=s0
for i in range(n):
    e=arg[i][s];res.append((s,e));s=e
for i,(s,e) in enumerate(res):
    out[i]['seg']=int(s);out[i]['t0']=float(S[s]['inizio'])
json.dump(out,open('cards.json','w'),ensure_ascii=False,indent=1)
for i,o in enumerate(out):
    print(i,o['arg'],o['reg'][:8],'%d:%04.1f'%(o['t0']//60,o['t0']%60),'|',o['testo'][:55],'||',S[o['seg']]['testo'][:45])

# --- affinamento a livello di parola ---
Wd=a['W']; Wn=[ (stem(norm(w[1])[0]) if norm(w[1]) else '') for w in Wd]
res2=[];prevk=0
for i,o in enumerate(out):
    st=[stem(w) for w in norm(o['testo']) if len(w)>=5]
    first=list(dict.fromkeys(st))[:10]
    allst=set(st)
    # finestra: da prima parola del segmento assegnato -10 a inizio segmento successivo+15
    s_=o['seg']; e_=res[i][1]
    ks=[k for k,w in enumerate(Wd) if S[s_]['inizio']-3<=w[0]<=(S[min(e_,m-1)]['inizio']+3)]
    best=(-1,None)
    for k in ks:
        if k<prevk: continue
        win=set(Wn[k:k+35])
        sc=len([f for f in first if f in win])
        # preferisci inizio dove la prima parola utile compare subito
        early=sum(1 for f in first[:3] if f in set(Wn[k:k+12]))
        v=sc+0.7*early
        if v>best[0]+1e-9:best=(v,k)
    v,k=best
    frac=len([f for f in first if f in set(Wn[(k or 0):(k or 0)+60])])/max(1,min(len(first),10)) if k is not None else 0
    o['t0']=float(Wd[k][0]) if k is not None else o['t0']; o['match']=round(frac,2)
    if k is not None: prevk=k
    o['saltata']= frac<0.4
json.dump(out,open('cards.json','w'),ensure_ascii=False,indent=1)
print('---')
for i,o in enumerate(out):
    print(i,o['arg'],'%d:%04.1f'%(o['t0']//60,o['t0']%60),o['match'],'SALTATA' if o['saltata'] else '','|',o['testo'][:50])
