import json,re,sys
sys.path.insert(0,'/home/user/work/build')
P=json.load(open('pezzi.json')); S=json.load(open('/home/user/work/trasc/lez16.json'))
rows=[]
for name,rg in P.items():
    a0,b1=rg[0][0],rg[-1][1]
    # segmento che termina al taglio
    seg=[s for s in S if s['inizio']<b1+0.05]
    s=seg[-1] if seg else None
    # ultime parole prima di b1
    ws=[(t,tok) for x in S for t,tok in x['parole'] if t<=b1+0.02]
    txt=''.join(tok for t,tok in ws[-12:]).split()[-8:]
    ok='sì' if s and s['fine']<=b1+0.6 and re.search(r'[.!?…]$',s['testo'].strip()) else 'verificare'
    rows.append(f"| {name} | {a0/60:.1f}→{b1/60:.2f} min | «…{' '.join(txt)}» | {ok} |")
print('\n'.join(rows))
