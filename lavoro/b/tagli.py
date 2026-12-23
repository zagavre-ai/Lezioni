import sys,json; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from prof import *
P=json.load(open(W+'/pieces.json'))
mm=lambda t:f'{int(t//60)}:{int(t%60):02d}'
rows=[]
newstart=0
for k,p in enumerate(P):
    a,b=p['a'],p['b']
    ws=[w for w in words if a<=w[0]<=b]
    first=' '.join(w[1] for w in ws[:7]); last=ws[-8:]
    lastt=' '.join(w[1] for w in last)
    fin='sì' if last[-1][1].rstrip().endswith(('.','?','!')) else 'no'
    ini='sì' if ws[0][1][:1].isupper() else 'no'
    rows.append((k,mm(a),mm(b),first,lastt,ini,fin))
print('| Pezzo | Inizio (min nel video della prof) | Fine | Prime parole | Ultime 8 parole | Inizia con frase intera | Finisce con frase intera |')
print('|---|---|---|---|---|---|---|')
for r in rows: print('| D%d | %s | %s | %s | %s | %s | %s |'%r)
