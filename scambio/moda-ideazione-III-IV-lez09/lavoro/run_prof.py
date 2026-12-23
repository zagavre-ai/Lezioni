import sys,json,os
sys.path.insert(0,'/work/build')
import lesson_data as L, plan, prof
from engine import *
EXTRA=plan.EXTRA
PIECES=[p for p in plan.P if p[0]!='intro']
ARGT={a[0]:a for a in L.ARG}
# ordine per la numerazione (solo pagine dei pezzi prof; le altre schede si aggiungono in lesson.py)
def build_all(pagebase):
    res={}
    for pid,arg,i0,i1 in PIECES:
        t0,t1,keeps,rem=plan.piece(pid,i0,i1,**EXTRA.get(pid,{}))
        tmap,dur=prof.mapper(keeps)
        # intervallo tempi gruppi della parte
        lo=t0+0.0; hi=t1
        kws=ARGT[arg][2]
        sl=prof.piece_slides(pid,arg,kws,tmap,lo,hi)
        res[pid]=dict(t0=t0,t1=t1,keeps=keeps,dur=dur,slides=sl,arg=arg)
    return res
if __name__=='__main__':
    r=build_all({})
    page=1
    for pid,v in r.items():
        print(pid,round(v['dur'],1),len(v['slides']),'slide')
    json.dump({k:{'dur':v['dur'],'n':len(v['slides'])} for k,v in r.items()},open('/work/build/piece_info.json','w'))
