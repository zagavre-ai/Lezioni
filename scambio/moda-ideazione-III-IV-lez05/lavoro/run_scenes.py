import sys;sys.path.insert(0,'/home/user/w/pr2')
from scenes import *
from multiprocessing import Pool
def job(k):
    kind,n=k
    if kind=='T': run(f'T{n}',sc_titolo(n),4.7,[(SND+'titolo.wav',0.3,1.0)],step=2)
    elif kind=='Q': run(f'Q{n}',sc_quiz(n),3.6,[(SND+'quiz.wav',0.5,1.0)],step=2)
    elif kind=='COV':
        D=dur('BENVENUTO');run('COV',sc_cover(),D+1.0+2.5,[(VOX+'BENVENUTO.wav',1.0,1.0)],step=2)
    elif kind=='A':
        h,tot,au=sc_approf(n);run(f'A{n}',h,tot,au,step=1)
    elif kind=='M':
        h,tot,au,tm=sc_mappa(n);w=[(0,1.5)]+[(LEAD+t-0.3,LEAD+t+0.8) for t in tm.values()]
        run(f'M{n}',h,tot,au,wins=w)
    elif kind=='R':
        h,tot,au=sc_ripasso(n);run(f'R{n}',h,tot,au,step=2)
    elif kind=='GL': h,tot,au=sc_glossario();run('GL',h,tot,au,step=2)
    elif kind=='RF': h,tot,au=sc_rf();run('RF',h,tot,au,step=2)
    elif kind=='SP': h,tot,au=sc_spiegone();run('SP',h,tot,au,step=2)
    elif kind=='VER': h,tot,au=sc_verifica();run('VER',h,tot,au,step=2)
    elif kind=='CI': h,tot,au=sc_compiti_intro();run('CI',h,tot,au,step=2)
    elif kind=='C': h,tot,au=sc_compiti();run('C',h,tot,au,step=2)
jobs=[('COV',0),('VER',0),('CI',0),('C',0),('GL',0),('RF',0),('SP',0)]+[(k,n) for n in range(1,7) for k in ('T','A','R','Q')]+[('M',n) for n in (1,2,3,4,6)]
jobs=sorted(jobs,key=lambda j:{'A':0,'GL':0,'RF':0,'SP':0,'C':0}.get(j[0],1))
if __name__=='__main__':
    with Pool(3) as p:p.map(job,jobs,chunksize=1)
    print('FINITO',flush=True)
