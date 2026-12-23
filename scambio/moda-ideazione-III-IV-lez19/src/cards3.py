import json,re,difflib,sys
from pptx import Presentation
P=Presentation("/work/mat/Lezione 19/Lezione 19 - Il costume extraeuropeo.pptx")
raw=json.load(open('cards_raw.json')); W=raw['W']
def norm(w): return re.sub(r'[^a-z0-9àèéìòù]','',w.lower())
Wn=[norm(w[1]) for w in W]
WIN={2:(22.0,221),3:(221,333),4:(333,495),5:(495,589),6:(589,632),7:(632,692),8:(692,860),9:(860,912),10:(912,1048),11:(1048,1224),12:(1224,1410),13:(1410,1513),
17:(1595,1759),18:(1759,1884),19:(1884,1932),20:(1932,2043),21:(2043,2108),22:(2108,2155)}
END=('.','?','!',':',';')
def units(shape):
    out=[]
    for para in shape.text_frame.paragraphs:
        txt=re.sub(r'\s+',' ',''.join(r.text for r in para.runs).replace('\x0b',' ').replace('\u00a0',' ')).strip()
        if not txt: continue
        bul=bool(re.match(r'^[-•–]\s*',txt)); txt=re.sub(r'^[-•–]\s*','',txt)
        if bul or not out or out[-1][0] or out[-1][1].rstrip().endswith(END): out.append([bul,txt])
        else: out[-1][1]+=' '+txt
    res=[]
    for bul,t in out:
        t=t.replace('Chao- Fu','Chao-Fu')
        if bul: res.append(t); continue
        parts=re.split(r'(?<=[a-zàèéìòù0-9\)])\.\s+(?=[A-ZÀÈÉÌÒÙ])',t)
        res+=[p.strip() for p in parts if p.strip()]
    fin=[]
    for t in res:
        t=t[0].upper()+t[1:]
        t=t.rstrip(';').rstrip()
        if t[-1] not in '.:?!': t+='.'
        fin.append(t)
    return fin
slides={}
for i,s in enumerate(P.slides,1):
    cards=[];kw=[]
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            cards+=units(sh)
            for para in sh.text_frame.paragraphs:
                for r in para.runs:
                    if r.font.bold and len(r.text.strip())>2: kw.append(re.sub(r'\s+',' ',r.text.strip().strip(',')))
    slides[i]=dict(cards=cards,kw=kw)

seg=json.load(open('/work/lez/trasc.json'))
def cw(t): return {norm(w)[:7] for w in t.split() if len(norm(w))>=5}
def fz(a,b):
    return any(x==y or difflib.SequenceMatcher(None,x,y).ratio()>0.8 for x in a for y in b)
def sim(card,sg):
    A=cw(card); B=cw(sg['testo'])
    if not A or not B: return 0
    m=sum(1 for x in A if any(x==y or difflib.SequenceMatcher(None,x,y).ratio()>0.8 for y in B))
    return m/ (len(A)**0.5*len(B)**0.5)
# unisce frasi spezzate tra slide
order=sorted(WIN)
for k,i in enumerate(order[:-1]):
    nx=order[k+1]
    if nx!=i+1 and nx-i!=1: continue
    cs=slides[i]['cards']; n=slides[nx]['cards']
    if cs and n and cs[-1][-1]=='.' and n[0][0].isupper() and False: pass
for i in order:
    cs=slides[i]['cards']
    if cs and i+1 in slides and cs[-1].endswith('dei.') or (cs and cs[-1].endswith(('i.','della.')) and False): pass
# regole esplicite per le tre frasi spezzate tra slide
def join_next(i):
    a=slides[i]['cards']; b=slides[i+1]['cards']
    a[-1]=a[-1].rstrip('.')+' '+b[0][0].lower()+b[0][1:]; b.pop(0)
join_next(10); join_next(12)
# kimono: "sode e tamoto ... della" + "manica stessa; hakkake..."
a=slides[18]['cards']; b=slides[19]['cards']
a.append(None); 
a[-2]=a[-2]
tomoeri=a.pop(); 
# slide 18 ultima = "Sode e tamoto, ... della." ; slide 19 prima = "Manica stessa; hakkake e doura ...; furi e miyatsuguchi ..."
a[-1]=a[-1].rstrip('.')+' manica stessa.'
rest=b.pop(0)
for part in rest.split(';')[1:]:
    b.insert(len(b),part.strip()[0].upper()+part.strip()[1:].rstrip('.')+'.') if False else None
b[:0]=[ (p.strip()[0].upper()+p.strip()[1:]) for p in rest.split(';')[1:]]
for sl in slides.values():
    sl['cards']=[c if c.endswith(('.','?','!',':')) else c.rstrip(';')+'.' for c in sl['cards']]
# spezza gli elenchi con ';' (voci di elenco in un unico paragrafo)
for i in (9,17,18,21):
    new=[]
    for c in slides[i]['cards']:
        if ';' in c and not c.endswith(':'):
            ps=[p.strip() for p in c.split(';') if p.strip()]
            new+=[p[0].upper()+p[1:].rstrip('.')+'.' for p in ps]
        else: new.append(c)
    slides[i]['cards']=new
out={}
for i,(a,b) in WIN.items():
    cs=slides[i]['cards']
    sg=[x for x in seg if a-0.5<=x['inizio']<b]
    n,m=len(cs),len(sg)
    S=[[sim(c,g) for g in sg] for c in cs]
    # DP monotona: assegna ogni card a un segmento, non decrescente
    NEG=-1e9; dp=[[NEG]*m for _ in range(n)]; bk=[[0]*m for _ in range(n)]
    for j in range(m): dp[0][j]=S[0][j]-0.02*j if j<m else 0
    for ci in range(1,n):
        best=NEG;bj=0
        for j in range(m):
            if dp[ci-1][j]>best: best=dp[ci-1][j];bj=j
            # stesso segmento ammesso con penalita
            dp[ci][j]=best+S[ci][j]-(0.3 if bj==j else 0); bk[ci][j]=bj
    j=max(range(m),key=lambda x:dp[n-1][x]) if n else 0
    asg=[0]*n
    for ci in range(n-1,-1,-1):
        asg[ci]=j; j=bk[ci][j]
    times=[]
    for ci in range(n):
        times.append(round(sg[asg[ci]]['inizio'],2))
    # se piu carte sullo stesso segmento, distribuisci fino al successivo
    for ci in range(n):
        k=[x for x in range(n) if times[x]==times[ci]]
        if len(k)>1 and ci==k[0]:
            t0=times[ci]; nxt=[t for t in times if t>t0]; t1=min(nxt) if nxt else b
            tot=sum(len(cs[x]) for x in k); acc=0
            for x in k: times[x]=round(t0+(t1-t0)*acc/tot,2); acc+=len(cs[x])
    out[i]=dict(a=a,b=b,cards=[dict(t=t,testo=c,sim=round(S[ci][asg[ci]],2)) for ci,(t,c) in enumerate(zip(times,cs))],kw=slides[i]['kw'])
json.dump(out,open('cards.json','w'),ensure_ascii=False,indent=1)
for i,v in out.items():
    print('S',i,v['a'],v['b'])
    for c in v['cards']: print('   ',c['t'],c['sim'],c['testo'][:75])
