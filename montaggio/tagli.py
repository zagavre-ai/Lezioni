import json,sys
from lib import *
import prof
S=prof.S;PI=json.load(open(W+'/pieces.json'));PL={p['id']:p for p in json.load(open(W+'/plan.json'))}
def mm(x):return f'{int(x//60)}:{x%60:04.1f}'
rows=[];paus=[]
for part in (1,2):
    tl={n:(t,d) for n,t,d in json.load(open(W+f'/tl{part}.json'))['tl']}
    for pid in PI:
        if pid not in tl:continue
        t,d=tl[pid];p=PL[pid];s0=prof.S[p['seg0']];s1=prof.S[p['seg1']];R=PI[pid]['R']
        w1=' '.join(s1['testo'].split()[-8:]);w0=' '.join(s0['testo'].split()[:8])
        fin='sì' if s1['testo'].strip()[-1] in '.?!' else 'NO'
        rows.append(f"| Parte {part} | {pid} | {mm(t)} | {w0} | {mm(t+d)} | …{w1} | {fin} |")
        sil=PI[pid]['b']-PI[pid]['a']-PI[pid]['dur']
        paus.append(f"| {pid} | {mm(PI[pid]['a'])} → {mm(PI[pid]['b'])} | {len(R)-1} | {sil:.1f} |")
open(W+'/out/tabella_tagli.md','w').write("| Parte | Pezzo | Inizio nel video | Prime parole | Fine nel video | Ultime 8 parole | Frase finita |\n|---|---|---|---|---|---|---|\n"+'\n'.join(rows)+"\n\nPause accorciate (oltre 1,2 s → 0,6 s):\n\n| Pezzo | Tratto dell'originale | Pause accorciate | Secondi tolti |\n|---|---|---|---|\n"+'\n'.join(paus)+'\n')
print(open(W+'/out/tabella_tagli.md').read())
