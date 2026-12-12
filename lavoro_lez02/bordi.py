# -*- coding: utf-8 -*-
import json, re
import pezzi as PZ
def tabella(tl):
    st={n:(s,d) for n,s,d in tl}; T=json.load(open('trasc.json')); P=PZ.costruisci(); righe=[]
    for n,p in P.items():
        if n not in st: continue
        segs=[s for s in T if s['inizio']>=p['st']-0.01 and s['fine']<=p['en']+0.3]
        first=segs[0]['testo'].split(); last=segs[-1]['testo'].split()
        fin=bool(re.search(r'[.!?]["»”]?$',segs[-1]['testo'].strip()))
        a=st[n][0]; b=a+st[n][1]
        righe.append(f"| {n} | {int(a//60)}:{a%60:04.1f} | {' '.join(first[:6])} … | {int(b//60)}:{b%60:04.1f} | … {' '.join(last[-8:])} | {'sì' if fin else 'NO'} |")
    return '| Pezzo | Inizio | Prime parole | Fine | Ultime 8 parole | Frase finita |\n|---|---|---|---|---|---|\n'+'\n'.join(righe)
if __name__=='__main__':
    print(tabella(json.load(open('out/timeline_raw.json'))))
