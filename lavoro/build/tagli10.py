import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import json,re
import content as C
from common import B
S=json.load(open('/tmp/claude-0/w/trasc.json'))
sc=json.load(open(B+'/scenes_t.json'))
BLK={'02_intro':'D0','05_D1':'D1','10_D2A':'D2A','12_D2B':'D2B','17_D3':'D3','22_D4':'D4','27_D5':'D5'}
mm=lambda t:'%d:%02d'%(int(t//60),int(t%60))
rows=['| Pezzo | Inizio (minuto) | Prime parole | Fine (minuto) | Ultime parole | Frase finita |','|---|---|---|---|---|---|']
for s in sc:
    if s['name'] not in BLK: continue
    blk=BLK[s['name']]; d=C.D[blk]
    segs=[x for x in S if x['inizio']>=d['a']-0.3 and x['fine']<=d['b']+0.3]
    first=segs[0]['testo'][:60]; last=' '.join(segs[-1]['testo'].split()[-8:])
    rows.append(f"| {blk} | {mm(s['t0']+(0 if blk=='D0' else C.LEAD))} | {first} | {mm(s['t0']+s['dur'])} | …{last} | sì (da verificare sull'audio) |")
open(B+'/tabella_tagli.md','w').write('\n'.join(rows)+'\n'); print('\n'.join(rows))
