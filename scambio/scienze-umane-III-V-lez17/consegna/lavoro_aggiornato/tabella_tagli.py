import json,sys
sys.path.insert(0,'/home/user/w/b')
d=json.load(open('/home/user/w/trasc.json'))
tl={n:(t,l) for n,t,l in json.load(open('/home/user/w/out/timeline_Parte1.json'))}
import build_teacher as B
rows=[]
nomi={'INTRO':'INTRO','T1':'P1','T2':'P2','T3':'P3','T4':'P4','T5':'P5'}
for k,(a,b,_) in B.P.items():
    if k.startswith('T'): a-=0.5;b+=0.5
    # parole finite prima di b (b include 0,5 s di silenzio)
    segs=[s for s in d if s['fine']<=b+0.01 and s['inizio']<b]
    last=segs[-1];ws=last['testo'].split()[-8:]
    t0=tl[nomi[k]][0];fin=t0+tl[nomi[k]][1]-0.4
    # frase finita: ultimo segmento termina con . ? !
    ok='sì' if last['testo'].strip()[-1:] in '.?!' else 'NO'
    first=[s for s in d if s['inizio']>=a-0.01][:1]
    rows.append((k,f"{int(t0//60)}:{int(t0%60):02d}",f"{int(fin//60)}:{int(fin%60):02d}",' '.join(ws),ok,round(last['fine'],2),round(b,2)))
print('| pezzo | inizio | fine | ultime parole | frase finita | fine parlato (s sorgente) | taglio (s sorgente) |\n|---|---|---|---|---|---|---|')
for r in rows: print('| '+' | '.join(map(str,r))+' |')
