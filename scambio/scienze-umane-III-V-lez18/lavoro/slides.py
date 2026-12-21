# slide del prof (PDF LEZIONE 18) -> card intere; slide con piu' di 3 card divise in due
import re
TOPICS={1:"Il lavoro nella storia",2:"Il lavoro nel Novecento",3:"Il mercato del lavoro e la disoccupazione",4:"Le sfide di oggi"}
SLIDE_TOPIC={1:1,2:1,3:1,4:2,5:2,6:2,7:3,8:3,9:3,10:3,11:3,12:4,13:4,14:4,15:4}
KW={1:["Karl Marx","schiavi","servi","feudatari"],2:["lavoro salariato","salario","proletariato","prole"],3:["alienazione","sfruttamento","plusvalore"],
4:["riforme","sindacati","impiegati","precarietà"],5:["terziario","terziario avanzato","terziario in Rete"],6:["terzo settore","no profit","Welfare State"],
7:["forza-lavoro","merce atipica","legge bronzea"],8:["popolazione attiva","tasso di attività","tasso di occupazione","tasso di disoccupazione"],
9:["frizionale","strutturale","stagionale","ciclica"],10:["esercito di riserva","Ricardo","Garraty"],11:["Keynes","domanda aggregata","Welfare State"],
12:["Eurostat","divario","asili nido","STEM: scienza, tecnologia, ingegneria e matematica"],13:["flessibilità","turn over","precarietà"],14:["automazione","disoccupazione tecnologica","Keynes"],
15:["formazione permanente","hard skills","soft skills","skill mismatch"]}
def parse():
    pages=open('/tmp/w/b/w.txt').read().split('\f')[1:16]
    out={}
    for n,p in enumerate(pages,1):
        ls=[l.strip() for l in p.split('\n') if l.strip()]
        title=ls[0]; cards=[]
        for l in ls[1:]:
            if re.match(r"^[A-ZÀ-ÙL][^:]{2,75}:\s",l) and (not cards or re.search(r'[.;)»"]$',cards[-1][1].strip()) or not cards):
                lb,_,tx=l.partition(':'); cards.append([lb+':',tx.strip()])
            else: cards[-1][1]+=' '+l
        out[n]=(title,[tuple(c) for c in cards])
    return out
P=parse()
S={}; SPLIT={}   # SPLIT[n] = lista di (sid, [indici card globali])
for n,(title,cards) in P.items():
    k=len(cards)
    import math
    def H(c): return max(1,math.ceil((len(c[0])+len(c[1])+1)/60))*60+44
    budget=600 if len(title)<=34 else 540
    groups=[];cur=[];acc=0
    for i,c in enumerate(cards):
        if cur and (len(cur)==3 or acc+H(c)>budget): groups.append(cur);cur=[];acc=0
        cur.append(i);acc+=H(c)
    groups.append(cur)
    SPLIT[n]=[]
    for gi,g in enumerate(groups):
        sid=f'S{n}' if len(groups)==1 else f'S{n}{"abcdef"[gi]}'
        S[sid]=dict(topic=SLIDE_TOPIC[n],title=title,cards=[cards[i] for i in g],kw=KW[n][:5],n=n)
        SPLIT[n].append((sid,g))
def loc(n,c):
    for sid,g in SPLIT[n]:
        if c in g: return sid,g.index(c)
# eventi (t_sorgente, slide, card globale)
RAW={
1:[(74,1,0),(88,1,1),(116,1,2),(123,1,3),(154,1,0),(162,1,1),(169,1,2),(176,1,3),(186,2,0),(193,2,1),(212,2,2),(220,2,3),(230,2,2),(255,2,1),(266,2,2),(275,2,3),
   (287,3,0),(294,3,0),(326,3,1),(335,3,2),(350,3,3),(373,3,0),(386,3,1),(391,3,2),(400,3,3)],
2:[(409,4,0),(414,4,0),(446,4,1),(452,4,2),(462,4,3),(478,4,4),(497,4,0),(515,4,1),(521,4,2),(527,4,3),(542,4,4),
   (553,5,0),(578,5,1),(586,5,2),(616,5,3),(624,6,0),(631,6,1),(636,6,2),(643,6,3),(661,6,4),
   (688,5,0),(699,5,1),(704,5,2),(725,5,3),(735,6,0),(746,6,1),(752,6,2),(760,6,3),(769,6,4)],
3:[(777,7,1),(816,7,2),(831,7,3),(855,7,0),(863,7,1),(871,7,2),(886,7,3),
   (897,8,0),(906,8,0),(916,8,1),(926,8,2),(934,8,3),(940,8,4),(945,9,0),(949,9,1),(956,9,2),(959,9,3),(970,9,4),
   (979,8,0),(989,8,1),(996,8,2),(1002,8,3),(1007,8,4),(1014,9,0),(1026,9,1),(1034,9,2),(1044,9,3),(1050,9,4),
   (1062,10,0),(1069,10,0),(1090,10,1),(1098,10,2),(1113,10,3),(1128,11,0),(1147,11,1),(1174,11,2),(1177,11,3),
   (1194,10,0),(1208,10,1),(1217,10,2),(1226,10,3),(1235,11,0),(1249,11,1),(1259,11,2),(1266,11,3)],
4:[(1277,12,0),(1285,12,0),(1302,12,2),(1313,12,1),(1323,12,3),(1330,12,4),(1350,12,0),(1360,12,1),(1366,12,2),(1376,12,3),(1384,12,4),
   (1397,13,1),(1407,13,0),(1428,13,2),(1442,13,3),(1453,13,4),(1471,13,0),(1480,13,1),(1494,13,2),(1505,13,3),(1517,13,4),
   (1531,14,0),(1552,14,1),(1566,14,2),(1579,14,4),(1588,14,3),(1606,14,0),(1612,14,1),(1623,14,2),(1630,14,3),(1641,14,4),
   (1655,15,0),(1660,15,0),(1664,15,1),(1690,15,2),(1711,15,3),(1726,15,4),(1744,15,5),(1761,15,0),(1768,15,1),(1778,15,2),(1788,15,3),(1795,15,4),(1806,15,5)],
}
EV={k:[(t,)+loc(n,c) for t,n,c in v] for k,v in RAW.items()}
