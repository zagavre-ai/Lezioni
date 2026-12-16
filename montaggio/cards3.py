import json,re
a=json.load(open('an.json'));W=a['W'];C=json.load(open('cards2.json'))
ss=[k for k in range(len(W)) if k==0 or re.search(r'[.?!]$',W[k-1][1])]
prev=-1.0
for i,c in enumerate(C):
    k=min(range(len(W)),key=lambda q:abs(W[q][0]-c['t1']))
    cand=[q for q in ss if q<=k and W[k][0]-W[q][0]<=14 and W[q][0]>prev+0.5]
    c['t']=W[cand[-1]][0] if cand else c['t1']   # inizio frase parlata più vicino prima di t1
    # se più card cadono nella stessa frase, la successiva parte dal suo punto trovato
    if c['t']<=prev: c['t']=max(c['t1'],prev+1.0)
    prev=c['t']
json.dump(C,open('cards3.json','w'),ensure_ascii=False,indent=1)
def at(t,n=8):
    k=min(range(len(W)),key=lambda k:abs(W[k][0]-t));return ' '.join(w[1] for w in W[k:k+n])
for i,c in enumerate(C):print(i,'%d:%04.1f'%(c['t']//60,c['t']%60),'|',c['testo'][:30],'=>',at(c['t']))
