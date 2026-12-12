# -*- coding: utf-8 -*-
# Ordine della lezione e numerazione delle pagine (le stesse pagine vanno nella dispensa).
import json
R=json.load(open('slides_prof.json'))['R']
nfig={'D1b':1}
def n_slide(d): return len(R[d]['slides'])+nfig.get(d,0)
SEQ=[('COP','cop'),('SPR','D0')]   # copertina; poi prof intro sulla copertina (stessa pagina)
ordine=[]
def add(i,tipo,n=1): ordine.append((i,tipo,n))
add('COPERTINA','pag')           # pagina 1 (copertina; anche D0)
for k,(pezzi,app) in enumerate([(['D1a','D1b'],'A2'),(['D2a','D2b'],'A3'),(['D3'],'A5'),(['D4a','D4b'],'A6')],1):
    add('T%d'%k,'pag')
    if k==1: add('D1a','pag',n_slide('D1a')); add('A2','pag'); add('D1b','pag',n_slide('D1b'))
    if k==2: add('D2a','pag',n_slide('D2a')); add('A3','pag'); add('D2b','pag',n_slide('D2b'))
    if k==3: add('D3','pag',n_slide('D3')); add('A5','pag')
    if k==4: add('D4a','pag',n_slide('D4a')); add('A6','pag'); add('D4b','pag',n_slide('D4b'))
    add('M%d'%k,'pag'); add('S%d'%k,'pag'); add('Q%d'%k,'pag')
for i,n in (('GL',4),('RF',3),('MF',1),('VF',1),('COMPITI',5)): add(i,'pag',n)
PAG={}; p=1
for i,t,n in ordine:
    PAG[i]=p; p+=n
if __name__=='__main__':
    print(PAG, 'pagine',p-1)
