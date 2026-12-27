# -*- coding: utf-8 -*-
import json,re,math,sys
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
import numpy as np, subprocess
LAV='/tmp/claude-0/s/518906046507/scratchpad/lav'
units=json.load(open(f'{LAV}/units.json')); tr=json.load(open(f'{LAV}/trasc.json'))
path=json.load(open(f'{LAV}/path.json')); simv=json.load(open(f'{LAV}/simv.json'))
DROP={109,183,184,227,228,229,230,231,259,264}
# 'unità' modificate: unione e sigle spiegate
def fix_units():
    u=[dict(x) for x in units]
    # 244+245: frase spezzata dal salto di pagina
    u[244]['t']=u[244]['t']+' '+u[245]['t']; u[245]['t']=None
    return u
U=fix_units()
def expand(i,t):
    t=t.strip()
    t=t[0].upper()+t[1:] if U[i]['b'] else t
    rep={179:('DOCG (Garantita)','DOCG (Denominazione di Origine Controllata e Garantita)'),180:('DOC (Controllata)','DOC (Denominazione di Origine Controllata)'),
         182:None}
    if i in rep and rep[i]: t=t.replace(*rep[i])
    if i==182:
        t=t.replace('come IGT (IGP) da','come IGT (Indicazione Geografica Tipica, IGP) da').replace('passaggio a DOC;','passaggio a DOC (Denominazione di Origine Controllata);').replace('passaggio a DOCG.','passaggio a DOCG (Denominazione di Origine Controllata e Garantita).')
    t=re.sub(r'\bmg/l\b','mg/l (milligrammi per litro)',t,count=1)
    t=re.sub(r'(?<![m])\bg/l\b','g/l (grammi per litro)',t,count=1) if 'mg/l' not in t else t
    t=re.sub(r'\bkcal\b','kcal (chilocalorie)',t,count=1)
    t=re.sub(r'\bml\b','ml (millilitri)',t,count=1)
    t=t.replace('(milligrammi per litro) (milligrammi','(milligrammi')
    return t
# --- tempi delle card (secondi sul video sorgente) ---
def card_times():
    N=len(units); T=[None]*N
    anc=[i for i in range(N) if simv[i]>=1.0 and i not in DROP and U[i]['t']]
    for i in anc: T[i]=tr[path[i]]['inizio']
    words=[len((U[i]['t'] or '').split()) for i in range(N)]
    for i in range(N):
        if T[i] is not None or i in DROP or not U[i]['t']: continue
        a=max([k for k in anc if k<i],default=None); b=min([k for k in anc if k>i],default=None)
        if a is None: T[i]=T[b]-0.5*(b-i)
        elif b is None: T[i]=T[a]+6.0*(i-a)
        else:
            wa=sum(words[a:i]); wt=sum(words[a:b]); T[i]=T[a]+(T[b]-T[a])*wa/max(wt,1)
    # monotono
    last=-1
    for i in range(N):
        if T[i] is None: continue
        if T[i]<last+0.8: T[i]=last+0.8
        last=T[i]
    return T
CT=card_times()
ARGS=[
 dict(id='A1',n=1,titolo="Acque, bibite e succhi di frutta",label="ACQUE, BIBITE E SUCCHI",u=(0,44),seg=(8,120)),
 dict(id='A2',n=2,titolo="Caffè, tè e cacao: le bevande nervine",label="BEVANDE NERVINE",u=(45,106),seg=(120,275)),
 dict(id='A3',n=3,titolo="Il vino: dall’uva alla bottiglia",label="IL VINO",u=(107,143),seg=(275,349)),
 dict(id='A4',n=4,titolo="Il vino: qualità, alterazioni e salute",label="IL VINO",u=(144,231),seg=(349,484)),
 dict(id='A5',n=5,titolo="La birra",label="LA BIRRA",u=(232,260),seg=(484,537)),
 dict(id='A6',n=6,titolo="I superalcolici: distillati e liquori",label="DISTILLATI E LIQUORI",u=(261,287),seg=(537,581)),
]
# inserti: (argomento, nome, segmento da cui riprende la prof)
INSERTI={'A1':[('INS_A1_RESIDUO',42),('AP_A1',93)],'A2':[('INS_A2_CAFFE',188),('INS_A2_TE',234)],'A3':[('AP_A3',288),('INS_A3_VINIFICAZIONE',326)],
 'A4':[('AP_A4',384),('INS_A4_SPUMANTE',418),('INS_A4_CALORIE',449)],'A5':[('INS_A5_BIRRA',519)],'A6':[('INS_A6_DISTILLAZIONE',557),('AP_A6',574)]}
# fine pezzo dopo l'ultimo inserto: AP finale per A2,A5 (a fine argomento)
CUTEND={234:233}  # seg 233 «Quindi, ehm…» = incespicamento a fine pezzo: non si tiene
FINE_AP={'A2':'AP_A2','A5':'AP_A5'}
KW=[ (0,3,["Acque minerali naturali","Acqua potabile","Residuo fisso","Ministero della Salute","Potabilizzazione"]),
 (4,7,["Residuo fisso","Minimamente mineralizzate","Oligominerali","Minerali","Ricche di sali"]),
 (8,13,["Anidride carbonica","Degassata","Rinforzata","Gassata naturale","Effervescente"]),
 (14,24,["Sali prevalenti","Bicarbonate","Solfate","Calciche","Sodiche"]),
 (25,26,["Acque di sorgente","Acque da tavola","Acqua di soda","Acqua di seltz"]),
 (27,35,["Bibite","Analcoliche","Zuccheri semplici","Gassose","Sport drink"]),
 (36,44,["Succhi di frutta","Nettare","Concentrato","Pastorizzazione","Frutta sana"]),
 (45,66,["Coffea","Arabica e Robusta","Drupa","Torrefazione","Caffeina"]),
 (67,87,["Camellia sinensis","Tè verde","Tè nero","Polifenoli","EGCG"]),
 (88,102,["Theobroma cacao","Cabosse","Fermentazione","Teobromina","Burro di cacao"]),
 (103,106,["Camomilla","Maté","Cola","Caffeina","Alcaloidi"]),
 (107,113,["Vite","Enologia","Grappolo","Acino","Indice di maturazione"]),
 (114,127,["Vendemmia","Pigiatura","Mosto","Fermentazione alcolica","Vinificazione"]),
 (128,143,["Colmature e travasi","Stabilizzazione","Invecchiamento","Bouquet","Imbottigliamento"]),
 (144,167,["Difetti","Malattie","Casse","Aerobiche","Anaerobiche"]),
 (168,184,["Etanolo","DOP e DOCG","DOC","IGP e IGT","Vini varietali"]),
 (185,205,["Spumante","Metodo classico","Metodo Charmat","Vini liquorosi","Vini passiti"]),
 (206,231,["Calorie vuote","Unità alcolica","Alcolemia","Alcolismo","Resveratrolo"]),
 (232,260,["Malto d’orzo","Luppolo","Fermentazione","Grado Plato","Lager e Ale"]),
 (261,287,["Distillati","Liquori","Rettificazione","Amari","Alambicco"])]
def kw(i):
    for a,b,k in KW:
        if a<=i<=b: return k
    return []
def est_h(t):
    lines=math.ceil(len(t)*1.08/55)
    return lines*60+50
def group(idx,limit=740):
    """Raggruppa le unità (indici) in schermate: max 3 card."""
    G=[];cur=[];h=0
    for i in idx:
        t=expand(i,U[i]['t']); hh=est_h(t)+24
        if cur and (len(cur)>=3 or h+hh>limit):
            carry=[]
            if len(cur)>1 and U[cur[-1]]['t'].rstrip().endswith(':'): carry=[cur.pop()]
            G.append(cur); cur=carry; h=sum(est_h(expand(j,U[j]['t']))+24 for j in cur)
        cur.append(i);h+=hh
    if cur: G.append(cur)
    return [g for g in G if g]
def keep_list(a_seg,b_seg,first=False):
    """Intervalli sorgente da tenere per i segmenti a_seg..b_seg-1, con pause accorciate."""
    S=tr[a_seg:b_seg]
    t0=S[0]['inizio']-0.15
    if a_seg>0: t0=max(t0,tr[a_seg-1]['fine']+0.2)
    tend=S[-1]['fine']+0.35
    if b_seg<len(tr): tend=min(tend,tr[b_seg]['inizio']-0.2)
    ks=[];cur=t0
    for k in range(len(S)-1):
        g=S[k+1]['inizio']-S[k]['fine']
        endsent=S[k]['testo'].rstrip().endswith(('.','?','!'))
        if (endsent and g>1.2) or (not endsent and g>2.5):
            tgt=0.6 if endsent else 1.0
            c1=S[k]['fine']+tgt/2; c2=S[k+1]['inizio']-tgt/2
            ks.append((cur,c1)); cur=c2
    ks.append((cur,tend))
    return ks
def out_time(ks,t):
    acc=0.0
    for a,b in ks:
        if t<a: return acc
        if t<=b: return acc+(t-a)
        acc+=b-a
    return acc
def build():
    plan=[]  # lista ordinata di pezzi
    plan.append(dict(kind='COV',name='COV',pages=1))
    # intro D0: seg 3..7
    ks=keep_list(3,8)
    plan.append(dict(kind='PROF',name='D0',arg=None,seg=(3,8),keep=ks,units=[],pages=1))
    for A in ARGS:
        a=A['id']; plan.append(dict(kind='T',name='T'+str(A['n']),arg=a,pages=1))
        cuts=[(c,nm) for nm,c in INSERTI.get(a,[])]
        # sequenza: prof da seg0 a cut1, insert1, prof da cut1 a cut2 ...
        pts=[A['seg'][0]]+[c for c,_ in cuts]+[A['seg'][1]]
        names=[nm for _,nm in cuts]
        if a in FINE_AP: names.append(FINE_AP[a])
        for k in range(len(pts)-1):
            plan.append(dict(kind='PROF',name=f"{a}{'abcdefg'[k]}",arg=a,seg=(pts[k],CUTEND.get(pts[k+1],pts[k+1])),pages=0,units=[]))
            if k<len(names): plan.append(dict(kind='INS',name=names[k],arg=a,pages=1))
        if a in ('A1','A2','A4','A5','A6'):
            plan.append(dict(kind='MAP',name={'A1':'M1','A2':'M2','A4':'M4','A5':'M3','A6':'M5'}[a],arg=a,pages=1))
        plan.append(dict(kind='PIL',name='P'+str(A['n']),arg=a,pages=1))
        plan.append(dict(kind='Q',name='Q'+str(A['n']),arg=a,pages=5))
    return plan
def assign():
    plan=build()
    for A in ARGS:
        a=A['id']; ps=[p for p in plan if p['kind']=='PROF' and p.get('arg')==a]
        for p in ps:
            p['keep']=keep_list(*p['seg'])
            t0=tr[p['seg'][0]]['inizio']; t1=tr[p['seg'][1]]['inizio'] if p['seg'][1]<len(tr) else 1e9
            idx=[i for i in range(A['u'][0],A['u'][1]+1) if i not in DROP and U[i]['t'] and t0-0.01<=CT[i]<t1-0.01]
            p['units']=idx
    # unità non assegnate (tempi fuori dai pezzi)
    asg=set(i for p in plan if p['kind']=='PROF' for i in p['units'])
    miss=[i for i in range(len(units)) if i not in asg and i not in DROP and U[i]['t']]
    return plan,miss
if __name__=='__main__':
    plan,miss=assign()
    print('non assegnate:',miss)
    tot=0
    for p in plan:
        if p['kind']=='PROF':
            d=sum(b-a for a,b in p['keep']); tot+=d
            G=group(p['units'])
            print(p['name'],p['seg'],'durata',round(d),'unità',len(p['units']),'schermate',len(G))
    print('tot prof min',tot/60)
