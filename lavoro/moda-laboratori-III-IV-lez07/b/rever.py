import sys,json
sys.path.insert(0,'/home/user/w/b')
from scenes import *
V=json.load(open(W+'dati/verifica_finale.json'))['domande']
for k,q in enumerate(V):
    wrong=q['sbagliate'][:2]; pos=(k*2+1)%3; opts=wrong[:pos]+[q['corretta']]+wrong[pos:]
    L=max(len(o) for o in opts)+len(q['domanda'])
    dur=11.0 if L<260 else (15.0 if L<520 else 19.0)
    quiz(f'VER_{k+1:02d}',k+1,len(V),q['domanda'],opts,pos,tagname='VERIFICA FINALE',dur=dur,long=True)
    print(k+1,flush=True)
