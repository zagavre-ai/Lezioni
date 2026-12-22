import numpy as np, json, subprocess, sys
sys.path.insert(0,'/work/L')
C='/work/c/'
SRC=C+'Lezione 11/Lezione 11 - Giacche.mp4'
env=np.load(C+'env.npy'); FR=0.02
TR=json.load(open(C+'trasc.json'))
THR=-33.0
# silenzi
sil=[];i=0;n=len(env)
while i<n:
    if env[i]<THR:
        j=i
        while j<n and env[j]<THR: j+=1
        if (j-i)*FR>=0.2: sil.append((i*FR,j*FR))
        i=j
    else: i+=1
# pezzi: (id, primo istante parlato, ultimo istante parlato) da trascrizione
PEZZI=[("T1",2.0,270.4),("T2",271.3,492.1),("T3",492.9,797.2),("T4",797.8,982.9),("T5",983.6,1195.4),("T6",1196.2,1388.2),("T7",1389.6,1539.1),("T8",1539.7,1831.3)]
# fine frase: fine segmento con . ? !
ends=[s['fine'] for s in TR if s['testo'].rstrip()[-1:] in '.?!']
def sil_after(t):  # primo silenzio che inizia dopo t-0.2
    for a,b in sil:
        if b>t+0.05 and a>t-0.3: return a,b
def sil_before(t): # silenzio che finisce poco prima/dopo t (inizio parlato)
    best=None
    for a,b in sil:
        if a<t+0.1 and b>t-1.5: best=(a,b)
    return best
def ranges(s0,e0):
    sb=sil_before(s0); S=max(sb[0],min(sb[1]-0.15,s0-0.15)) if sb else s0-0.15
    sa=sil_after(e0-0.15); E=min(sa[1]-0.1, sa[0]+0.35) if sa else e0+0.3
    # E almeno oltre l'ultimo suono
    E=max(E,e0)
    R=[];cur=S
    for a,b in sil:
        if a<=S+0.2 or b>=E-0.2: continue
        L=b-a
        frase=any(abs(a-x)<0.6 for x in ends)
        if (frase and L>1.2) or L>2.5:
            keep=0.3 if (frase and L>1.2) else 0.5
            R.append((cur,a+keep)); cur=b-keep
    R.append((cur,E))
    return R
if __name__=='__main__':
    out={}
    for pid,a,b in PEZZI:
        R=ranges(a,b); out[pid]=R
        d=sum(y-x for x,y in R)
        print(pid,'orig %.1f-%.1f'%(R[0][0],R[-1][1]),'tagli',len(R)-1,'durata %.1f'%d)
    json.dump(out,open('/work/L/prof/ranges.json','w'))
