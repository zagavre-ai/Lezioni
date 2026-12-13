import sys,json,re
sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from comune import *; from piano import PEZZI
def mm(t): return '%d:%02d'%(t//60,t%60)
def righe(P,tl):
    st={n:(s,l) for n,s,l in tl};out=[]
    for n,arg,fa,fb in PEZZI:
        if n not in st: continue
        s,l=st[n]; f=F[fb]; w=f['testo'].split()[-8:]; fin=bool(re.search(r'[.?!…]["»”]?$',f['testo'].strip()))
        # inizio: prime 6 parole
        w0=F[fa]['testo'].split()[:6]
        out.append(f"| {n} | {mm(s)} | {' '.join(w0)} … | {mm(s+l)} | … {' '.join(w)} | {'sì' if fin else 'NO'} |")
    return out
if __name__=='__main__':
    for P in ('P1','P2'):
        tl=json.load(open(f'/work/parte_{P}.timeline.json')); print('\n'.join(righe(P,tl)))
