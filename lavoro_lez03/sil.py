import numpy as np, json
x=np.load('src16k.npy'); fr=160
n=len(x)//fr; e=np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1))+1e-9
db=20*np.log10(e)
# smooth 3 frames (30ms) max
from numpy.lib.stride_tricks import sliding_window_view as sw
dbs=np.concatenate([db[:1],sw(db,3).max(1),db[-1:]]) if False else db
sil=dbs<-36
iv=[];i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        iv.append((i*0.01,j*0.01)); i=j
    else: i+=1
iv=[(a,b) for a,b in iv if b-a>=0.35]
S=json.load(open('../tr/trasc.json'))
ends=[(s['fine'],s['testo'].strip()) for s in S]
def prev_text(t):
    c=[x for x in ends if x[0]<=t+0.4]
    return c[-1][1] if c else ''
out=[]
for a,b in iv:
    pt=prev_text(a)
    out.append({'a':round(a,2),'b':round(b,2),'d':round(b-a,2),'frase':bool(pt[-1:] in '.?!'),'prev':pt[-40:]})
json.dump(out,open('sil.json','w'),ensure_ascii=False)
L=[o for o in out if o['d']>1.2]
print(len(out),len(L),sum(1 for o in L if o['frase']), sum(o['d']-0.6 for o in L if o['frase']), sum(o['d']-0.6 for o in L))
for o in L[:15]: print(o)
