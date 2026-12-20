import json,re,unicodedata,subprocess,numpy as np,sys
sys.path.insert(0,'/home/user/w/lib')
from lib import *
WK='/home/user/w/work/'
S=48000
def load_audio():
    b=open(WK+'aud_prof.wav','rb').read();i=b.find(b'data')+8
    a=np.frombuffer(b[i:i+(len(b)-i)//4*4],np.int16).reshape(-1,2)
    return a
def silence_runs(a):
    m=np.abs(a.astype(np.float32)).mean(axis=1)
    fr=480; n=len(m)//fr
    r=m[:n*fr].reshape(n,fr).mean(axis=1)
    thr=max(np.percentile(r,8)*2.2,30)
    sil=r<thr
    runs=[];i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]:j+=1
            runs.append((i*.01,j*.01));i=j
        else:i+=1
    return runs,thr
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
def words():
    d=json.load(open(WK+'trasc.json'));out=[]
    for s in d:
        cur=None
        for t,w in s['parole']:
            if w.startswith(' ') or cur is None:
                if cur:out.append(tuple(cur))
                cur=[float(t),w.strip()]
            else:cur[1]+=w
        if cur:out.append(tuple(cur))
    return out
def clean_pages():
    P=json.load(open('/home/user/w/dati/pagine.json'));R={}
    for k,v in P.items():
        cards=[];intro=None
        for p in v['par']:
            p=re.sub(r'\s+',' ',p).strip()
            p=p.replace('comportamento devianze:','comportamento deviante:')
            p=p[0].upper()+p[1:]
            if p.endswith(':') and len(p)<=90:intro=p;continue
            cards.append({'t':p,'intro':intro});intro=None
        R[int(k)]={'titolo':v['titolo'],'cards':cards}
    return R
KW={2:['norme sociali','regole scritte e non scritte','aspettative reciproche','norme esplicite e implicite'],
3:['Sumner','stateways','mores','folkways'],4:['norme implicite','norme esplicite','Gazzetta Ufficiale'],
5:['istituzione','norme coordinate','ruoli e modelli','entità simboliche'],6:['status','ruolo','pluralità'],
7:['status ascritti','status acquisiti','conflitto inter-ruolo','conflitto intra-ruolo'],
8:['specializzazione','moltiplicazione dei compiti','funzioni manifeste','funzioni latenti'],
9:['organizzazione','burocrazia','Max Weber','gerarchia','impersonalità'],
10:['trasposizione delle mète','personalità burocratica','impatto sull\'utente'],
11:['devianza','concetto relativo','carattere trasversale'],
12:['Merton','divario tra fini e mezzi','conformismo e ritualismo','rinuncia e ribellione'],
13:['cybercrime','femminicidio','Convenzione di Istanbul'],
14:['etichettamento','devianza primaria','devianza secondaria','stigma'],
15:['controllo sociale','controllo formale','controllo informale','strumenti interiori'],
16:['istituzioni totali','Goffman','supplizio','carcere moderno','teorie della pena']}
TOPICS=[
 dict(n=1,nome='Le norme sociali',a=18,b=345,win=[(18,171,2,None),(171,345,3,None)]),
 dict(n=2,nome='Le istituzioni, gli status e i ruoli',a=345,b=797,win=[(345,395,5,None),(395,471.5,8,None),(471.5,521,4,None),(521,576,5,None),(576,740,6,None),(740,797,7,None)]),
 dict(n=3,nome='Le organizzazioni e la burocrazia',a=797,b=1104,win=[(797,886,9,None),(886,941,10,None),(941,999.5,8,None),(999.5,1061,9,None),(1061,1104,10,None)]),
 dict(n=4,nome='La devianza',a=1104,b=1298,win=[(1104,1214.5,11,None),(1214.5,1298,13,[1,2])]),
 dict(n=5,nome='Le teorie sulla devianza',a=1298,b=1788,win=[(1298,1364.5,12,None),(1364.5,1485.5,12,None),(1485.5,1596,13,[0]),(1596,1788,14,None)]),
 dict(n=6,nome='Il controllo sociale e le istituzioni totali',a=1788,b=2256.2,win=[(1788,1920.5,15,None),(1920.5,2256.2,16,None)]),
]
def align(win,cards,W):
    ws=[(t,norm(w)) for t,w in W if win[0]<=t<win[1]]
    STOP={'nella','della','delle','degli','dello','dalla','sono','sulla','tutti','anche','quali','quale','questo','essere','stesso','ogni','loro','come','tramite'}
    starts=[win[0]];prev=0
    for k in range(1,len(cards)):
        toks={norm(x) for x in re.findall(r"[\wàèéìòù']+",cards[k]['t']) if len(x)>=5}-STOP
        sc=[]
        for j in range(prev+1,len(ws)):
            seg={w for _,w in ws[j:j+12]};sc.append((len(toks&seg),j))
        best=max([x for x,_ in sc],default=0)
        pick=None
        if best>=3:
            for x,j in sc:
                if x>=max(3,round(0.4*best)) and ws[j][0]>starts[-1]+4:pick=j;break
        if pick is not None:
            # move back to first matching word in the segment
            starts.append(ws[pick][0]);prev=pick
        else:
            lo=starts[-1];hi=win[1];rem=len(cards)-k
            starts.append(lo+(hi-lo)/(rem+1))
            prev=max(prev,next((i for i,(t,_) in enumerate(ws) if t>=starts[-1]),prev))
    return starts
