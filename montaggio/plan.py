import json,re,sys
from lib import *
from slides import *
from playwright.sync_api import sync_playwright
S=json.load(open(W+'/../w/trasc.json'))
C=json.load(open(W+'/cards_al.json'))
BOLD=sorted(json.load(open(W+'/bold.json')),key=lambda s:-len(s))
# --- tempi: interpola i None
n=len(C);known=[i for i in range(n) if C[i]['t0'] is not None]
for i in range(n):
    if C[i]['t0'] is None:
        a=max([k for k in known if k<i],default=None);b=min([k for k in known if k>i],default=None)
        if a is None: C[i]['t0']=C[b]['t0']-1.0*(b-i)
        elif b is None: C[i]['t0']=C[a]['t1']+1.0*(i-a)
        else:
            ta=C[a]['t0'];tb=C[b]['t0'];C[i]['t0']=ta+(tb-ta)*(i-a)/(b-a)
        C[i]['interp']=True
# monotonia
for i in range(1,n):
    if C[i]['t0']<C[i-1]['t0']+1.2: C[i]['t0']=C[i-1]['t0']+1.2
# --- schede lista corte: unisci
def merge():
    out=[];i=0
    while i<n:
        c=C[i]
        if len(c['testo'])<75 and i+1<n and len(C[i+1]['testo'])<75 and not c['testo'].endswith(':'):
            grp=[c];j=i+1;tot=len(c['testo'])
            while j<n and len(C[j]['testo'])<75 and tot+len(C[j]['testo'])<200 and len(grp)<5 and C[j]['t0']-grp[0]['t0']<14:
                grp.append(C[j]);tot+=len(C[j]['testo']);j+=1
            if len(grp)>1:
                out.append({'idx':[g['i'] for g in grp],'t0':grp[0]['t0'],'testo':'<br>'.join('• '+esc(g['testo'].rstrip('.')) for g in grp),'html':True});i=j;continue
        out.append({'idx':[c['i']],'t0':c['t0'],'testo':esc(c['testo']),'html':True});i+=1
    return out
M=merge()
# --- argomenti e intestazioni (per indice carta PDF)
ARG=[(1,"Classificazione e tipologie della ristorazione",1,37),(2,"La ristorazione collettiva e i sistemi di produzione",38,99),
     (3,"Catering, banqueting e organizzazione degli eventi",100,151),(4,"Donne in cucina, buffet, eventi e colazioni",152,199)]
HEAD=[(0,0,"La lezione in sintesi"),(1,5,"I pubblici esercizi e la legge 287/1991"),(6,6,"Perché si ricorre a un servizio ristorativo"),
(7,9,"Commerciale e collettiva: i due segmenti"),(10,15,"La ristorazione commerciale tradizionale"),(16,17,"Alta qualità e ristorazione a tema"),
(18,24,"La neoristorazione"),(25,25,"Food delivery, catering e banqueting"),(26,27,"Il cuoco: versatilità e scelta del lavoro"),
(28,34,"Le opportunità d'impiego del cuoco"),(35,37,"Commerciale o collettiva: la scelta professionale"),
(38,40,"Che cos'è la ristorazione collettiva"),(41,41,"Lo sviluppo nel dopoguerra"),(42,44,"Le figure e l'organizzazione del servizio"),
(45,51,"I sistemi di produzione e distribuzione"),(52,53,"La catena del caldo e del freddo"),(54,61,"Gli ambiti della ristorazione collettiva"),
(62,67,"La ristorazione aziendale"),(68,73,"La ristorazione socio-sanitaria"),(74,83,"La ristorazione scolastica"),
(84,85,"Ristorazione comunitaria o assistenziale"),(86,90,"Ristorazione viaggiante: a terra, a bordo, su strada e per mare"),
(91,98,"In volo, nello spazio e su rotaia"),(99,99,"Il catering industriale"),
(100,103,"Catering e banqueting"),(104,106,"Gli obblighi per aprire l'attività"),(107,114,"I banchetti: congressuali, aziendali, privati e cerimoniali"),
(115,119,"Il menu e i servizi accessori"),(120,127,"L'organizzazione di un evento"),(128,132,"La scheda planning operativo"),
(133,138,"Il personale: inside e outside banqueting"),(139,144,"Le nuove figure professionali"),(145,151,"Event planner, home chef e nuove tendenze"),
(152,156,"Le grandi donne della cucina"),(157,164,"Gender gap e parità di genere"),(165,170,"Il servizio a buffet"),(171,176,"L'allestimento del buffet"),
(177,185,"Le tipologie di buffet"),(186,189,"La disposizione dei tavoli"),(190,195,"Gli eventi a buffet"),(196,199,"La prima colazione")]
def head_of(ci):
    for a,b,t in HEAD:
        if a<=ci<=b: return (a,b,t)
def arg_of(ci):
    for a in ARG:
        if a[2]<=ci<=a[3]: return a
    return None
# --- pezzi del docente (segmenti)
PIECES=[('PI',0,2,0),('A1a',3,32,1),('A1b',33,105,1),('A2a',106,151,2),('A2b',152,223,2),('A3a',224,238,3),('A3b',239,322,3),('A4a',323,389,4),('A4b',390,424,4)]
def piece_of_seg(s):
    for p in PIECES:
        if p[1]<=s<=p[2]: return p
def build():
    # assegna ogni carta (merge) al pezzo in base al tempo
    for m in M:
        t=m['t0'];seg=min(range(len(S)),key=lambda s:abs(S[s]['inizio']-t) if S[s]['inizio']<=t+0.05 else 1e9)
        m['pz']=piece_of_seg(seg)[0]
    res=[]
    with sync_playwright() as p:
        br=browser(p);pg=br.new_page(viewport={'width':1920,'height':1080})
        for P in PIECES:
            cs=[m for m in M if m['pz']==P[0]]
            slides=[];cur=[];curh=None
            def flush():
                nonlocal cur
                if cur: slides.append(cur);cur=[]
            for m in cs:
                hd=head_of(m['idx'][0])
                if cur and (hd!=head_of(cur[0]['idx'][0]) or len(cur)>=3):flush()
                if cur:
                    h=measure(pg,[x['testo'] for x in cur]+[m['testo']])
                    if h>1000:flush()
                cur.append(m)
            flush()
            res.append((P,slides))
        br.close()
    return res
if __name__=='__main__':
    R=build();out=[];page=0
    for P,sl in R:
        pj={'id':P[0],'seg0':P[1],'seg1':P[2],'arg':P[3],'slides':[]}
        for g in sl:
            page+=1
            hd=head_of(g[0]['idx'][0]);ar=arg_of(g[0]['idx'][0])
            raw=[x['testo'] for x in g]
            plain=' '.join(re.sub('<[^>]+>',' ',x) for x in raw).lower()
            kw=[];used=''
            for b in BOLD:
                if b.lower() in plain and not any(b.lower() in k.lower() for k in kw) and len(b)<=34 and not re.match(r'^[+\-]?\d',b):
                    kw.append(b[0].upper()+b[1:])
                if len(kw)>=5:break
            pj['slides'].append({'page':page,'kick':(ar[1] if ar else 'La ristorazione').upper(),'title':hd[2] if hd else '', 'cards':raw,'t0':[x['t0'] for x in g],'kw':kw,'idx':[x['idx'] for x in g]})
        out.append(pj)
    json.dump(out,open(W+'/plan.json','w'),ensure_ascii=False,indent=1)
    for pj in out: print(pj['id'],len(pj['slides']),[round(s['t0'][0]/60,1) for s in pj['slides']][:6])
