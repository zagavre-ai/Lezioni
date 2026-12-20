# -*- coding: utf-8 -*-
import json, openpyxl, os
import contenuto as C
OUT = '/home/user/w/b/consegna'; os.makedirs(OUT, exist_ok=True)
Q = {}
for k in range(1, 6):
    nome, items = C.QUIZ[k]; assert len(items) == 5
    Q['Q%d' % k] = {'title': 'Quiz %d · %s' % (k, nome), 'items': [{'p': p, 'a': a, 'w': w, 'ref': r} for p, a, w, r in items]}
json.dump(Q, open(OUT + '/quiz_argomenti.json', 'w'), ensure_ascii=False, indent=1)
wb = openpyxl.load_workbook('/home/user/w/mat/f/DOMANDE LEZIONE 11.xlsx'); ws = wb.active
items = []
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0]: items.append({'p': str(r[0]).strip(), 'a': str(r[1]).strip(), 'w': [str(x).strip() for x in r[2:5] if x]})
json.dump({'title': 'Verifica finale', 'soglia': 80, 'items': items}, open(OUT + '/verifica_finale.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'titolo': 'Compiti · ' + C.TITOLO, 'esercizi': [{'testo': t} for t in C.COMPITI]}, open(OUT + '/compiti.json', 'w'), ensure_ascii=False, indent=1)
print(len(items), 'domande verifica')
