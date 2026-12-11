import numpy as np, json
x=np.load('/home/user/w/b/src16k.npy'); fr=160; n=len(x)//fr
db=20*np.log10(np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1))+1e-9)
T=json.load(open('/home/user/w/b/Tsnap.json'))
CUTPAUSE=(910.86,911.50)
def c(t):  # tempo sorgente -> tempo pulito
    return t-(CUTPAUSE[1]-CUTPAUSE[0]) if t>=CUTPAUSE[1] else (t if t<=CUTPAUSE[0] else CUTPAUSE[0])
def cutpoint(t, lo=1.0, hi=0.05):
    i=int(t*100); seg=db[i-int(lo*100):i-int(hi*100)]
    w=np.convolve(seg,np.ones(10)/10,'valid'); k=w.argmin()
    return round((i-int(lo*100)+k+5)/100,2), float(w.min())
if __name__=='__main__':
    for name,t in [('A1',20.0)]+[('u%d'%u,T[u]) for u in (2,14,20,42,67,74,107,161,175,177)]:
        print(name,t,cutpoint(t))
