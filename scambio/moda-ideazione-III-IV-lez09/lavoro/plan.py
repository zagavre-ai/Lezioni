import json
T=json.load(open('/work/asr/trasc.json'))
# pezzi del docente: id -> (argomento, inizio_seg, fine_seg)  (indici dei segmenti VAD)
P=[('intro',0,0,1),('A1',1,2,30),('A2a',2,31,74),('A2b',2,75,84),('A3a',3,85,115),('A3b',3,116,138),('A4',4,139,170),('A5a',5,172,194),('A5b',5,195,219),('A6',6,219,231)]
EXTRA={'A5b':{'t_end':2072.75},'A6':{'t_start':2073.4}}
def endsent(t): return t.strip()[-1:] in '.?!'
def piece(pid,i0,i1,t_start=None,t_end=None):
    """ritorna (t0,t1,keeps[(a,b)], removed[(a,b)]) in tempi originali"""
    t0=(t_start if t_start is not None else T[i0]['inizio'])-0.15
    t1=(t_end if t_end is not None else T[i1]['fine'])+0.3
    keeps=[];cur=t0;rem=[]
    for i in range(i0,i1):
        g0=T[i]['fine'];g1=T[i+1]['inizio'];gap=g1-g0
        if gap>2.5 or (gap>1.2 and endsent(T[i]['testo'])):
            keep=1.0 if gap>2.5 else 0.6
            ca=g0+keep/2;cb=g1-keep/2
            keeps.append((cur,ca));rem.append((ca,cb));cur=cb
    keeps.append((cur,t1))
    return t0,t1,keeps,rem
if __name__=='__main__':
    tot=0
    for pid,arg,i0,i1 in P:
        kw={}
        if pid=='A5b': kw['t_start']=None
        t0,t1,k,r=piece(pid,i0,i1,**EXTRA.get(pid,{}))
        d=sum(b-a for a,b in k); tot+=d
        print(pid,round(t0,1),round(t1,1),'dur',round(d,1),'rimossi',round(sum(b-a for a,b in r),1),len(r))
    print(tot)
