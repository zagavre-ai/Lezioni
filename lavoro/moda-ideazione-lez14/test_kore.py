import sys; sys.path.insert(0,'/tmp/w/prod')
import kore, lib, json
shots='/tmp/w/prod/shots/'; import os; os.makedirs(shots,exist_ok=True)
def fake(id,data,durata,audio,extra_audio=()):
    t=durata-3.0 if data.get('type')!='dark' or data.get('mode')=='lista' else 3.0
    if id in('T1','Q1','VE','CI'): t=3.0
    lib.scatto(data,t,shots+id+'.png')
    r=lib.misura_layout(data); bad=[x for x in r if x[4]>1030 or x[3]>1900]
    print(id,round(durata,1),'FUORI:' if bad else 'ok',bad[:3]); return dict(id=id,file=None,durata=durata)
kore.finish=fake
a=sys.argv[1:]
K=kore
if 'T' in a: K.titolo(1,7); K.quiz(1,20)
if 'C' in a: K.cover(1); K.argomenti(6)
for n in ['T1','T2','T3','T4','T5','T6']:
    if n in a: K.approf(n,17)
if 'SAP' in a: K.sapevi(61)
for n in range(1,7):
    if f'R{n}' in a: K.pillola(n,19)
for n in (1,2,3,4):
    if f'M{n}' in a: K.mappa(n,18)
if 'MF' in a: K.mappa_finale(79)
if 'GL' in a: K.glossario(77)
if 'RF' in a: K.ripasso_finale(78)
if 'CO' in a: K.compiti(81)
