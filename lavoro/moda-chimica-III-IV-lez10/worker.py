import sys,json
names=sys.argv[1:]; sys.argv=['x']
sys.path.insert(0,'/work/lez10')
from run_pieces import *
base=json.load(open(B+'/pages_base.json'))
for nm,a,b,n in L:
    if nm in names:
        r=piece(nm,a,b,TIT[n],f'ARGOMENTO {n} · LA PROFESSORESSA SPIEGA',base[nm]); print(nm,'ok',round(r['dur'],1),flush=True)
print('FINE',names,flush=True)
