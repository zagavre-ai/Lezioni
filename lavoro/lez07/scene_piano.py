# definizione delle scene Kore della lezione
import sys; sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from kore import *
IMG='/work/img/'
APT={'AP1':'La poliaddizione a catena','AP2a':'Il polipropilene e le sue configurazioni','AP2b':'Dal PVC al Movil T','AP2c':'Il Teflon e la sinterizzazione','AP2d':'Il Kuralon, dal polivinilacetato',
     'AP3a':'Acriliche e modacriliche','AP3b':'Il poliestere PET','AP3c':'Il nylon 6,6','AP4':'Al microscopio: le fibre sintetiche'}
APIMG={'AP2a':'IMG_rete_pesca','AP2c':'IMG_tuta_astronauta','AP2d':'IMG_tendaggi_tappeto','AP3b':'IMG_pilling_maglione'}
ARG_DI={'AP1':1,'RIP1':1,'MAP1':1,'AP2a':2,'AP2b':2,'AP2c':2,'AP2d':2,'RIP2':2,'MAP2':2,'AP3a':3,'AP3b':3,'AP3c':3,'RIP3':3,'MAP3':3,'AP4':4,'RIP4':4,'MAP4':4}
TAIL=0.6
def items_voce(n,da=0,off=0.0,bolden=False):
    fr=T[n][da:]; ts=[t for t in inizi(n,off)[da:]]
    return fr,ts
def ap_spec(n):
    fr=T[n]; ts=[max(0.35,t) for t in inizi(n)]; ts[0]=0.5
    items=[{'h':bold(f),'g':0} for f in fr]
    D=VT[n]['dur']+TAIL
    imgs={0:IMG+APIMG[n]+'.png'} if n in APIMG else None
    return dict(titolo=APT[n],items=items,tstart=ts,D=D,larg=960 if imgs else 1330,imgs=imgs,audio=[voce(n,0.0)])
def build_ap(br,n,pag0):
    s=ap_spec(n); return bianca(br,n,s['titolo'],s['items'],s['tstart'],s['D'],pag0,larg=s['larg'],imgs=s['imgs'],audio=s['audio'])
def conta_ap(br,n):
    s=ap_spec(n); return conta_bianca(br,s['items'],s['larg'],s['titolo'])

# ---------- struttura delle due Parti ----------
PROF_SLIDES={'D1a':8,'D1b':8,'D2a':10,'D2b':7,'D2c':9,'D2d':12,'D2e':10,'D2f':9,'D3a':5,'D3b':11,'D3c':8,'D3d':9,'D4a':6,'D4b':12}
def spiegone_items():
    fr=T['SPIEGONE'];g=[0]+[1]*4+[2]*5+[3]
    return [{'h':bold(f),'g':g[i]} for i,f in enumerate(fr)]
def gloss_items():
    out=[]
    for i,f in enumerate(T['GLOSS']):
        if i>0 and ': ' in f: a,b=f.split(': ',1); h=f'<b>{a}</b>: {b}'
        else: h=f
        out.append({'h':h,'g':0})
    return out
def compiti_items(): return [{'h':f,'g':0} for f in T['COMPITI']]
COMPITI_OFF=2.72
P1=['SIGLA','COVER','D0','T1','D1a','AP1','D1b','MAP1','RIP1','Q1','T2','D2a','AP2a','D2b','D2c','AP2b','D2d','AP2c','D2e','AP2d','D2f','MAP2','RIP2','Q2']
P2=['SIGLA','SPIEGONE','T3','D3a','AP3a','D3b','AP3b','D3c','AP3c','D3d','MAP3','RIP3','Q3','T4','D4a','AP4','D4b','MAP4','RIP4','Q4','GLOSS','RIPFIN','MAPFIN','VERIFICA','FINALE','CIN','COMPITI']
def pagine_nodo(br,n):
    if n in PROF_SLIDES: return PROF_SLIDES[n]
    if n.startswith('AP'): return conta_ap(br,n)
    if n=='SPIEGONE': return conta_bianca(br,spiegone_items(),960,'Ripasso della prima parte')
    if n=='GLOSS': return conta_bianca(br,gloss_items(),1330,'Glossario')
    if n=='COMPITI': return conta_bianca(br,compiti_items(),1330,'Compiti')
    if n=='MAPFIN': return 4
    if n in ('SIGLA','FINALE','D0'): return 0
    return 1
def piano_pagine(br):
    res={}
    for P,nm in ((P1,'P1'),(P2,'P2')):
        p=1;res[nm]={}
        for n in P:
            c=pagine_nodo(br,n); res[nm][n]=(p,c); p+=c
        res[nm]['_tot']=p-1
    return res

# ---------- costruttori ----------
PAGE=json.load(open('/work/dati/pagine.json'))
def pag(P,n): return PAGE[P][n][0]
def build_titolo(br,k,P):
    n=f'T{k}'; return blu(br,n,f'ARGOMENTO {k}',ARGS[k],'',[],[],3.4,pag(P,n),[jingle('titolo',0.0)])
def build_rip(br,k,P):
    n=f'RIP{k}'; tt=[t+3.4 for t in inizi(n)][1:]; righe=[bold(f) for f in T[n][1:]]
    D=3.4+VT[n]['dur']+TAIL
    return blu(br,n,'RIPASSO',ARGS[k],'',righe,tt,D,pag(P,n),[jingle('repaso',0.0),voce(n,3.4)])
def build_quiz(br,k,P):
    n=f'Q{k}'; return blu(br,n,f'QUIZ · ARGOMENTO {k}',f'Quiz {k}',f'{ARGS[k]}. Cinque domande: per continuare serve almeno l\'80%.',[],[],4.6,pag(P,n),[jingle('quiz',0.5)])
def build_ripfin(br,P):
    n='RIPFIN'; tt=[t+3.4 for t in inizi(n)][1:]
    righe=[bold(f) for f in T[n][1:]]; D=3.4+VT[n]['dur']+TAIL
    return blu(br,n,'RIPASSO FINALE','Argomento per argomento','',righe,tt,D,pag(P,n),[jingle('repaso',0.0),voce(n,3.4)])
def build_verifica(br,P):
    return blu(br,'VERIFICA','VERIFICA DI SBARRAMENTO','Verifica finale','Dodici domande sull\'intera lezione. Per superarla serve almeno l\'80%.',[],[],4.6,pag(P,'VERIFICA'),[jingle('quiz',0.5)])
def build_cin(br,P):
    return blu(br,'CIN','COMPITI','Compiti','Svolgi gli esercizi della lezione.',[],[],3.5,pag(P,'CIN'),[jingle('titolo',0.0)])
def build_map(br,k,P):
    n=f'MAP{k}'; m=[x for x in json.load(open(H+'mappe.json')) if x['id']==k][0]
    return mappa(br,n,m,inizi(n),VT[n]['dur'],pag(P,n),[voce(n,0.0),jingle('trans',VT[n]['dur']+0.15,-4.0)])
def build_spiegone(br,P):
    items=spiegone_items();ts=[max(0.35,t) for t in inizi('SPIEGONE')];ts[0]=0.5
    imgs={1:'/work/mappa1.png',2:'/work/mappa2.png'}
    return bianca(br,'SPIEGONE','Ripasso della prima parte',items,ts,VT['SPIEGONE']['dur']+TAIL,pag(P,'SPIEGONE'),larg=960,imgs=imgs,chiavi_on=False,audio=[voce('SPIEGONE',0.0)])
def build_gloss(br,P):
    items=gloss_items();ts=[max(0.35,t) for t in inizi('GLOSS')];ts[0]=0.5
    return bianca(br,'GLOSS','Glossario',items,ts,VT['GLOSS']['dur']+TAIL,pag(P,'GLOSS'),chiavi_on=False,audio=[voce('GLOSS',0.0)])
def build_compiti(br,P):
    items=compiti_items();ts=[max(0.35,t) for t in inizi('COMPITI',COMPITI_OFF)];ts[0]=0.5
    D=VT['COMPITI']['dur']-COMPITI_OFF+TAIL
    return bianca(br,'COMPITI','Compiti',items,ts,D,pag(P,'COMPITI'),chiavi_on=False,audio=[voce('COMPITI',0.0,COMPITI_OFF)])
def build_cover(br):
    n='INTRO'; pg=br.pagina('cover.html'); d=f'{WK}/COVER'; os.makedirs(d,exist_ok=True)
    tt=inizi(n); pg.evaluate("setSteps(%s)"%json.dumps([[tt[0]]]+[[tt[i]] for i in range(1,5)]))
    D=VT[n]['dur']+TAIL
    def shot(k):
        fn=f'{d}/{k}.png'
        if not os.path.exists(fn): pg.screenshot(path=fn)
        return fn
    fin=[(0.2,1.2)]+[(tt[i]-0.25,0.7) for i in range(1,5)]
    fr=frames_eventi(shot,lambda t:pg.evaluate(f"render({t:.4f})"),D,fin)
    pg.close(); encode('COVER',fr,D,[voce(n,0.0)]); return dict(nome='COVER',dur=D,pagine=1)
def build_mapfin(br,P):
    from PIL import Image
    n='MAPFIN'; tt=inizi(n); D=VT[n]['dur']+2.0; d=f'{WK}/MAPFIN'; os.makedirs(d,exist_ok=True)
    pgb=br.pagina('blu.html'); pgb.evaluate("setup(%s)"%json.dumps(dict(kicker='MAPPE',titolo='Le mappe della lezione',sotto='',righe=[],t=[],materia=MAT,pagina=pag(P,'MAPFIN'))))
    pgb.evaluate("render(5)"); pgb.screenshot(path=d+'/blu.png'); pgb.close()
    ims=[Image.open(d+'/blu.png').convert('RGB')]+[Image.open(f'/work/mappa{i}.png').convert('RGB') for i in range(1,5)]
    # i fotogrammi delle mappe devono avere il numero di pagina giusto: le mappe finali sono gia' con pagina del loro argomento -> rifatte qui
    pm=br.pagina('mappa.html'); M=json.load(open(H+'mappe.json')); ims=[ims[0]]
    for i,m in enumerate(M):
        m=dict(m);m['pagina']=pag(P,'MAPFIN')+i; pm.evaluate("setMap(%s)"%json.dumps(m,ensure_ascii=False)); pm.evaluate("render(999,%s)"%json.dumps([[0,1]]*len(m['nodi'])))
        pm.screenshot(path=f'{d}/m{i+1}.png'); ims.append(Image.open(f'{d}/m{i+1}.png').convert('RGB'))
    pm.close()
    starts=[0.0,tt[1],tt[2],tt[3],tt[4]]; fr=[];N=int(round(D*FPS));cur=0;last=None
    for nn in range(N):
        t=nn/FPS; k=max(i for i,s in enumerate(starts) if t>=s-0.0)
        if k>0 and t<starts[k]+0.4: key=('f',nn)
        else: key=('s',k)
        if key!=last:
            fn=f'{d}/f{nn:05d}.png'
            if key[0]=='f':
                a=(t-starts[k])/0.4; Image.blend(ims[k-1],ims[k],a).save(fn)
            else: ims[k].save(fn)
            fr.append([fn,0.0]);last=key
        fr[-1][1]+=1/FPS
    encode('MAPFIN',[tuple(x) for x in fr],D,[voce(n,0.0)]); return dict(nome='MAPFIN',dur=D,pagine=4)
