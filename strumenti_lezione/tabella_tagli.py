import json,re
P=json.load(open('piano.json'));start={n:t for n,t,d in P['tl']}
A=json.load(open('atomi.json'));tr=json.load(open('/tmp/claude-0/w/t/tr.json'))
rows=[]
def mm(t):return f'{int(t//60)}:{int(t%60):02d}'
for n,v in A.items():
    a0,b0=v['atomi'][0][0],v['atomi'][-1][1]
    toks=[(t,p) for s in tr for t,p in s['parole'] if a0<=t<=b0]
    first=''.join(p for t,p in toks[:10]).strip();last=''.join(p for t,p in toks[-14:]).strip()
    words=last.split()[-8:]
    fin=words[-1].endswith(('.','?','!')) if words else False
    sf=start[n]+0.7+v['durata']
    rows.append((n,mm(start[n]+0.7),mm(sf),' '.join(words),'sì' if fin else 'NO (controllare)',' '.join(first.split()[:6])))
print('| pezzo | inizio | fine | inizio (prime parole) | ultime 8 parole | frase finita |\n|---|---|---|---|---|---|')
for r in rows:print(f'| {r[0]} | {r[1]} | {r[2]} | {r[5]} | …{r[3]} | {r[4]} |')
