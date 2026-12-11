import json,re
P=json.load(open('plan.json'))['PI'];S=json.load(open('/home/user/w/tr/trasc.json'))
CUT=(910.86,911.50)
cl=lambda t:t-(CUT[1]-CUT[0]) if t>=CUT[1] else min(t,CUT[0])
def words(seg):
    W=[];cur=None
    for t,w in seg['parole']:
        if w.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[cl(t),w.strip()]
        else: cur[1]+=w
    if cur: W.append(cur)
    return W
rows=[]
for k,(s,e) in P.items():
    ws=[w for seg in S for w in words(seg)]
    inside=[w for w in ws if s<=w[0]<e]
    last=' '.join(w[1] for w in inside[-8:]);first=' '.join(w[1] for w in inside[:6])
    ok='sì' if re.search(r'[.?!…]$',inside[-1][1]) or k=='P6' else 'NO'
    # parola successiva dopo la fine (non deve cominciare prima di e)
    rows.append((k,s,e,first,last,ok))
with open('tabella_tagli.md','w') as f:
    f.write('| Pezzo | Inizio (min:s, tempo pulito) | Fine (min:s) | Prime parole | Ultime 8 parole | Frase finita |\n|---|---|---|---|---|---|\n')
    for k,s,e,a,b,ok in rows:
        f.write(f'| {k} | {int(s//60)}:{s%60:04.1f} | {int(e//60)}:{e%60:04.1f} | {a} | …{b} | {ok} |\n')
print(open('tabella_tagli.md').read())
