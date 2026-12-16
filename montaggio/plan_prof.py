import json, re, math
A=json.load(open('an.json'));W=A['W'];SIL=A['sil']
C=json.load(open('cards3.json'))
MAT="Laboratorio dei servizi enogastronomici · Settore Cucina"
# ---- override manuali (secondi) e card non dette
OVR={6:244.7}
DROP={16,41}
for i,c in enumerate(C):
    if i in OVR:c['t']=OVR[i]
C=[c for i,c in enumerate(C) if i not in DROP]
# card 2 (fattori storici): parte da 'varietà'
for c in C:
    if c['testo'].startswith('Questa straordinaria'):
        k=[w for w in W if 61<w[0]<80 and w[1].lower().startswith('variet')]
        c['t']=k[0][0]-1.0 if k else 70.0
# ---- pause da accorciare
def frame(t):return round(t*30)/30
removed=[]   # (a,b) orig da togliere
for a,b in SIL:
    d=b-a
    if a<2 or b>1508: continue
    prevw=[w for w in W if w[0]<a+0.05]; prev=prevw[-1][1] if prevw else ''
    sent=bool(re.search(r'[.?!]$',prev))
    if d>1.2 and sent: keep=0.6
    elif d>2.5: keep=1.0
    else: continue
    ra=frame(a+keep-0.15); rb=frame(b-0.15)
    if rb-ra>0.1: removed.append((ra,rb))
def newt(o):
    s=0
    for a,b in removed:
        if o>=b:s+=b-a
        elif o>a:s+=o-a
    return o-s
# ---- tagli pezzo (metà pausa tra due parole) 
def cut_before(t):
    """punto di taglio nel silenzio subito prima del tempo t (inizio frase)"""
    ks=[k for k,w in enumerate(W) if w[0]>=t-0.01][0]
    e=W[ks-1][3] if ks>0 else 0; s=W[ks][0]
    return frame((e+s)/2)
J='Innanzitutto'
def t_of(prefix,after):
    for w in W:
        if w[0]>=after and w[1].startswith(prefix): return w[0]
b1=t_of('Innanzitutto',40)
b2=435.5
b3=725.3
b4=[w for w in W if w[1].startswith('Passiamo') and 900<w[0]<960][0][0]
b5=1104.1
b6=1295.2
CUTS=[0.9,cut_before(b1),cut_before(b2),cut_before(b3),cut_before(b4),cut_before(b5),cut_before(b6),frame(1513.2)]
if __name__=='__main__':
    print('rimossi',[(round(a,2),round(b-a,2)) for a,b in removed])
    print('tagli',CUTS)
    for i in range(7):print(i,round(newt(CUTS[i+1])-newt(CUTS[i]),1))
    print(len(C),'card')
