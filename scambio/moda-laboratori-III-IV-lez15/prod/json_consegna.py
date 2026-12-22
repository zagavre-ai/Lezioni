import sys, json, glob, re, difflib
sys.path.insert(0, '/home/user/w/prod')
import contenuti as C, prof, frasi as F, openpyxl
O = '/home/user/w/out'; R = f'{O}/consegna'
import os; os.makedirs(R, exist_ok=True)
def tok(s): return set(re.findall(r'\w{4,}', s.lower()))
cards = {}
for pid in [p[0] for p in F.PEZZI]:
    cards.setdefault(pid, [c[1].replace('**', '') for c in prof.piano_pezzo(pid)['cards']])
ARGP = {0: ['D1', 'D2'], 1: ['D3', 'D4'], 2: ['D5'], 3: ['D6', 'D7']}
def ref(n, q, a):
    best = ('', 0); T = tok(q + ' ' + a)
    for p in ARGP[n]:
        for c in cards.get(p, []):
            sc = len(T & tok(c)) / (len(T) + 1)
            if sc > best[1]: best = (c, sc)
    return best[0] if best[1] > 0.2 else ''
quiz = {}
for n in range(4):
    its = []
    for q in C.QUIZ[n]:
        its.append({'p': q[0], 'a': q[1], 'w': list(q[2:]), 'ref': ref(n, q[0], q[1])})
    quiz['Q%d' % (n + 1)] = {'title': f'Quiz {n+1} · {C.QUIZ_TIT[n]}', 'items': its}
json.dump(quiz, open(f'{R}/quiz_argomenti.json', 'w'), ensure_ascii=False, indent=1)
ws = openpyxl.load_workbook(glob.glob('/home/user/w/mat/Lezione 15/*.xlsx')[0]).active
V = []; fix = []
for r in list(ws.iter_rows(values_only=True))[1:]:
    if not r[0]: continue
    tx = [str(x).strip() for x in r if x]
    for j, x in enumerate(tx):
        if 'prodottii' in x: fix.append({'prima': x, 'dopo': x.replace('prodottii', 'prodotti')}); tx[j] = x.replace('prodottii', 'prodotti')
    V.append({'p': tx[0], 'a': tx[1], 'w': tx[2:], 'ref': ''})
json.dump({'titolo': 'Verifica finale', 'soglia': 80, 'fonte': 'test Excel del docente (12 domande)', 'items': V, 'refusi_corretti': fix}, open(f'{R}/verifica_finale.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'titolo': 'Compiti', 'esercizi': [{'testo': t} for t in C.COMPITI]}, open(f'{R}/compiti.json', 'w'), ensure_ascii=False, indent=1)
print('json ok', sum(1 for n in quiz for i in quiz[n]['items'] if i['ref']), 'ref trovati su 20;', len(V), 'verifica;', fix)
