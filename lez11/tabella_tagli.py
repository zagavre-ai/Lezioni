# -*- coding: utf-8 -*-
# Tabella della fine (e dell'inizio) di ogni pezzo del docente: minuto nel video, parole, frase finita sì/no.
import json, re, sys
W = '/tmp/claude-0/s/509569554591/scratchpad/w'
tr = json.load(open(f'{W}/tr/prof.json'))
parole = []
for s in tr:
    cur = None
    for t, w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: parole.append(cur)
            cur = [t, w.strip()]
        else: cur[1] += w
    if cur: parole.append(cur)
tl = json.load(open(f'{W}/finale/timeline_Parte1.json'))
pos = {x[0][2:]: x for x in tl if x[0].startswith('D_')}
mm = lambda t: f'{int(t//60)}:{int(t%60):02d}'
R = ['| Pezzo | Fine nel video | Ultime parole del docente | Frase finita |', '|---|---|---|---|', ]
S = ['| Pezzo | Inizio nel video | Prime parole del docente |', '|---|---|---|']
for cid, x in pos.items():
    m = json.load(open(f'{W}/prof/{cid}.map.json')); a, b = m['iv'][0][0], m['iv'][-1][1]
    ult = [p for p in parole if p[0] <= b + 0.05 and p[0] >= m['iv'][-1][0]]
    ul = ' '.join(p[1] for p in ult)[-70:]
    segfine = [s for s in tr if abs(s['fine'] - b) < 0.6 or (s['inizio'] <= b <= s['fine'] + 0.6)]
    fin = bool(segfine) and segfine[-1]['testo'].strip()[-1:] in '.?!…' and abs(segfine[-1]['fine'] - b) < 0.8
    pri = [p for p in parole if p[0] >= a - 0.05][:8]
    R.append(f'| {cid} | {mm(x[1] + x[2])} | …{ul} | {"sì" if fin else "NO"} |')
    S.append(f'| {cid} | {mm(x[1])} | {" ".join(p[1] for p in pri)}… |')
open(f'{W}/tabella_tagli.md', 'w').write('\n'.join(R) + '\n\n' + '\n'.join(S) + '\n'); print('\n'.join(R))
