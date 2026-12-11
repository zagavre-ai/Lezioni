import sys,os
sys.path.insert(0,'.')
from common import *
from mk_prof import build_piece
P=pages()
json.dump(P,open(W+'/pages.json','w'))
for k in ['A1','A2','A3','A4','A5','concl']:
    titolo=ARGS[int(k[1])-1] if k[0]=='A' else 'Il filo conduttore'
    build_piece(k,P[k],titolo); print('ok',k,flush=True)
