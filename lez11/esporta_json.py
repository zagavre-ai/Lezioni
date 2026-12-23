import json, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dati import *
import openpyxl
W = '/tmp/claude-0/s/509569554591/scratchpad/w'
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
ARG = {1: 'I micronutrienti', 2: 'Le vitamine', 3: 'I sali minerali', 4: 'L’acqua', 5: 'Biomolecole, fitocomposti e fattori antinutrizionali'}
Q = {f'Q{a}': dict(title=f'Quiz · {ARG[a]}', soglia=0.8, domande=[dict(testo=q, opzioni=o, corretta=c, spiegazione=s) for q, o, c, s in QUIZ[a]]) for a in QUIZ}
json.dump(Q, open(f'{out}/quiz_argomenti.json', 'w'), ensure_ascii=False, indent=1)
json.dump(dict(titolo=f'Compiti · {TITOLO}', esercizi=[dict(testo=t) for t in COMPITI]), open(f'{out}/compiti.json', 'w'), ensure_ascii=False, indent=1)
ws = openpyxl.load_workbook(f'{W}/L/Lezione 11/Lezione 11 - Micronutrienti.xlsx').active; V = []
for r in list(ws.iter_rows(values_only=True))[1:]:
    if not r[0]: continue
    f = lambda x: f'{round(x*100)}%' if isinstance(x, float) and x < 1.5 else str(x)
    V.append(dict(testo=' '.join(str(r[0]).split()), corretta=f(r[1]), sbagliate=[f(x) for x in r[2:7]]))
json.dump(dict(titolo=f'Verifica di sbarramento · {TITOLO}', soglia=0.8, domande=V), open(f'{out}/verifica_sbarramento.json', 'w'), ensure_ascii=False, indent=1)
print('ok', len(V), 'domande verifica')
