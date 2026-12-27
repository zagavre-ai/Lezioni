# cards.py: frasi del PDF per argomento, tempi (sorgente) ancorati al parlato, poi mappati sulla timeline tagliata.
import json,re,unicodedata,sys
sys.path.insert(0,'/home/user/work/b')
import numpy as np
W='/home/user/work/'
segs=json.load(open(W+'trasc.json'))
sents=json.load(open(W+'b/sents.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]','',w)
def toks(s): return [norm(x)[:6] for x in s.split() if len(norm(x))>3]
HEAD=[(1,'GONNA BASE A TUBO'),(2,'GONNA FANTASIA CON PICCOLA SVASATURA'),(3,'GONNA FANTASIA CON GRANDE SVASATURA'),
      (4,'LA GONNA A PORTAFOGLIO'),(5,'GONNA CON PIEGHE DRITTE'),(6,'MINIGONNA A PORTAFOGLIO CON BASCHINA'),
      (7,'MAXI GONNA CONTROPIEGA'),(8,'GONNA CON PANNELLO'),(9,'MAXI GONNA LINEA A SIRENA'),(10,'GONNA CORTA CON LINEA JEANS'),
      (11,'GONNA CORTA CON MAXI VOLANT'),(12,'GONNA A 4 TELI'),(13,'GONNA A 2/4'),(14,'GONNA A 4/4'),(15,'GONNA PANTALONE')]
# 1) ripulisci frasi: togli titoli maiuscoli iniziali, pagina 1; assegna argomento
clean=[];topic=1
for pg,t in sents:
    if pg==1: continue
    for n,h in HEAD:
        if t.startswith(h) and n>1: topic=n
    m=re.match(r'^((?:[A-ZÀ-Ý0-9/\(\),\-]+\s+){2,})(?=[A-Z][a-zà-ù])',t+' ')
    if m and t.upper()!=t: t=t[len(m.group(1)):].strip()
    if t.startswith('GONNA BASE A TUBO'): t=t.replace('GONNA BASE A TUBO','').strip()
    clean.append([pg,t,topic])
# 2) unisci frasi spezzate dai salti pagina (minuscola iniziale) e elenchi puntati
cards=[]
for pg,t,tp in clean:
    if cards and cards[-1]['tp']==tp and (t[:1].islower() ):
        cards[-1]['txt']+=' '+t; continue
    if t.startswith('•') and cards and cards[-1]['tp']==tp:
        cards[-1]['txt']+='\n'+t; continue
    cards.append({'pg':pg,'txt':t,'tp':tp})
# frasi che finiscono con ':' + elenco: già unite. Frase di 1 sola parola/sigle brevi: ignora
cards=[c for c in cards if len(c['txt'])>25]
for c in cards:
    c['txt']=re.sub(r'\s+',' ',c['txt']).replace(' •','\n•').strip()
# 3) ancoraggio DP
S=[set(toks(s['testo'])) for s in segs]; n=len(segs); m=len(cards)
P=[set(toks(c['txt'])) for c in cards]
def sim(i,k):
    a=S[i]|(S[i+1] if i+1<n else set()); b=P[k]
    return 0 if len(b)<3 else len(a&b)/len(b)
sc=np.array([[sim(i,k) for i in range(n)] for k in range(m)])
thr=0.34
dp=np.zeros((m+1,n+1)); bt={}
for k in range(1,m+1):
    for i in range(1,n+1):
        best=dp[k][i-1]; mv='i'
        if dp[k-1][i]>best: best=dp[k-1][i]; mv='k'
        s=sc[k-1][i-1]
        if s>=thr and dp[k-1][i-1]+s>best: best=dp[k-1][i-1]+s; mv='m'
        dp[k][i]=best; bt[(k,i)]=mv
k,i=m,n; ass={}
while k>0 and i>0:
    mv=bt[(k,i)]
    if mv=='m': ass[k-1]=i-1; k-=1; i-=1
    elif mv=='k': k-=1
    else: i-=1
for k,c in enumerate(cards):
    c['seg']=ass.get(k); c['t']=None if k not in ass else segs[ass[k]]['inizio']
json.dump(cards,open(W+'b/cards_raw.json','w'),ensure_ascii=False,indent=0)
tot=sum(1 for c in cards if c['t'] is not None)
print(len(cards),'carte, ancorate',tot)
for tp in range(1,8):
    cs=[c for c in cards if c['tp']==tp]; print(tp,len(cs),sum(1 for c in cs if c['t'] is not None))
