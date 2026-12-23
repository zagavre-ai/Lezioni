# Piano delle slide della prof per ogni pezzo -> piano_prof.json
from prof import *
F=carica_frasi()
M=Misura()
piano=[];pagina_n=[0]
saltate=[]
for a in ARG:
    for k,(da,aa) in enumerate(a['pezzi']):
        fs=[f for f in F if da<=f['t0']<aa-0.5]
        buoni=[]
        for f in fs:
            if f['sc']<0.15: saltate.append((round(f['t0'],1),f['card'][:60],f['sc'])); continue
            buoni.append(f)
        # tempi monotoni
        last=da
        for f in buoni:
            if f['t0']<last+0.5: f['t0']=last+0.5
            last=f['t0']
        sl=raggruppa(buoni,M)
        piano.append(dict(arg=a['n'],pezzo=k,da=da,a=aa,slides=[dict(cards=[c['card'] for c in s],t0=[round(c['t0'],2) for c in s],p0=s[0]['p0'],imgs=IMG_PAG.get(s[0]['p0'],[])) for s in sl]))
M.chiudi()
json.dump(piano,open(f'{W}/piano_prof.json','w'),ensure_ascii=False,indent=1)
json.dump(saltate,open(f'{W}/frasi_saltate.json','w'),ensure_ascii=False,indent=1)
n=sum(len(p['slides']) for p in piano)
print('pezzi',len(piano),'slide',n,'frasi saltate',len(saltate))
for p in piano:
    ts=[s['t0'][0] for s in p['slides']]+[p['a']]
    gaps=[round(ts[i+1]-ts[i]) for i in range(len(ts)-1)]
    print('arg',p['arg'],p['pezzo'],'slide',len(p['slides']),'durate max',max(gaps),gaps[:30])
