import json, re, sys
import finale as F, contenuto as C, montaggio as M
man = json.load(open(F.B + '/manifest.json')); segs = json.load(open('/home/user/w/trasc.json')); T = json.load(open(F.DOC + '/tagli.json'))
mm = lambda t: '%d:%02d' % (int(t // 60), int(t % 60))
rows = ['| Pezzo | Inizio (minuto) | Prime parole | Fine (minuto) | Ultime parole | Frase finita |', '|---|---|---|---|---|---|']
for s in man:
    if s['kind'] != 'D': continue
    t = T[s['piece']]
    tok = [(a, b) for a, b in json.load(open('/home/user/w/words.json')) if t['s'] <= a <= t['e']]
    txt = ''.join(b for a, b in tok).strip(); wds = txt.split()
    prime = ' '.join(F.pulisci(' '.join(wds[:8])).split()); ult = F.pulisci(' '.join(wds[-8:]))
    fin = 'sì' if re.search(r'[.?!»]$', txt) else 'NO'
    rows.append('| %s | %s | %s… | %s | …%s | %s |' % (s['piece'], mm(s['t0']), prime, mm(s['t0'] + s['d']), ult, fin))
open(F.OUT + '/tabella_tagli.md', 'w').write('\n'.join(rows) + '\n'); print('\n'.join(rows))
