# Piano dei pezzi della prof (tempi sorgente) e mappa sorgente->uscita (pause tra frasi > 1,2 s portate a 0,6 s)
import json
SRC='/home/user/work/out/orig.mp4'
S=json.load(open('/home/user/work/out/trasc.json'))
# runs: (id, argomento, inizio_sorgente, fine_sorgente)  -- confini su fine frase, verificati sulla trascrizione
RUNS=[('R01',1,1.3,440.0),('R02',1,441.5,567.7),
      ('R03',2,568.4,661.5),('R04',2,662.6,914.1),
      ('R05',3,914.8,960.4),('R06',3,961.7,1398.5),('R07',3,1399.7,1475.7),('R08',3,1476.9,1804.8),
      ('R09',4,1806.4,2060.3),('R10',4,2062.3,2138.0)]
MARG_IN=0.45; MARG_OUT=0.45
def keeps(a,b):
    """intervalli sorgente da tenere per la run [a,b] (a,b = primo/ultimo istante di parlato)"""
    segs=[s for s in S if s['inizio']>=a-0.05 and s['fine']<=b+0.05]
    iv=[]; cur=a-MARG_IN
    cut=[]
    for p,n in zip(segs,segs[1:]):
        gap=n['inizio']-p['fine']
        if gap>1.2 and p['testo'].rstrip().endswith(('.','?','!')):
            iv.append((cur,p['fine']+0.3)); cur=n['inizio']-0.3; cut.append((round(p['fine'],2),round(gap,2)))
    iv.append((cur,b+MARG_OUT))
    return iv,cut
def total(iv): return sum(y-x for x,y in iv)
def src2out(iv,t):
    acc=0.0
    for x,y in iv:
        if t<x: return acc
        if t<=y: return acc+(t-x)
        acc+=y-x
    return acc
if __name__=='__main__':
    tot=0
    for rid,arg,a,b in RUNS:
        iv,cut=keeps(a,b); d=total(iv); tot+=d
        print(rid,arg,a,b,'src %.1f -> out %.1f, tagli %d'%(b-a,d,len(cut)))
    print('totale prof',round(tot,1))
