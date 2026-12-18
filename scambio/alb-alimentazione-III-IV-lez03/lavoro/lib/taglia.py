# piano dei tagli per un video: tiene tutto, accorcia le pause (tra frasi >1.2 s -> 0.6 s; dentro la frase >2.5 s -> 1.2 s)
import numpy as np, wave, json, sys
FPS=30
def fr(t): return round(t*FPS)/FPS
def silenzi(i, soglia=-38, minimo=0.2):
    w=wave.open(f'/home/work/aud/a{i}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    h=160; n=len(x)//h; r=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9; db=20*np.log10(r)
    q=db<soglia; out=[]; s=None
    for k,v in enumerate(q):
        if v and s is None: s=k
        if not v and s is not None:
            if (k-s)*0.01>=minimo: out.append((s*0.01,k*0.01))
            s=None
    if s is not None: out.append((s*0.01,n*0.01))
    return out, n*0.01
def piano(i):
    S=json.load(open(f'/home/work/trasc/v{i}.json')); W=[(t,p) for s in S for t,p in s['parole']]
    sil,dur=silenzi(i); keep=[]; pos=0.0; log=[]
    for s,e in sil:
        if e-s<=1.2: continue
        prima=[p for t,p in W if t<=s+0.05]; dopo=[t for t,p in W if t>=e-0.05]
        fine_frase = bool(prima) and prima[-1].strip()[-1:] in '.?!' or (prima and prima[-1].strip() in ('.','?','!'))
        if fine_frase: lascia=0.3
        elif e-s>2.5: lascia=0.6
        else: continue
        a=fr(s+lascia); b=fr(e-lascia)
        if b-a<0.2: continue
        keep.append((pos,a)); pos=b; log.append((round(s,2),round(e,2),'frase' if fine_frase else 'dentro',round(b-a,2)))
    keep.append((pos,fr(dur)))
    return keep, log
def mappa(keep):
    # restituisce funzione tempo sorgente -> tempo pulito
    cum=0.0; tab=[]
    for a,b in keep: tab.append((a,b,cum)); cum+=b-a
    def f(t):
        for a,b,c in tab:
            if a<=t<=b: return c+(t-a)
            if t<a: return c   # in un taglio: porta all'inizio del pezzo seguente
        return cum
    return f,cum
if __name__=='__main__':
    i=int(sys.argv[1]); k,l=piano(i); f,tot=mappa(k)
    json.dump({'keep':k,'log':l,'durata_pulita':tot},open(f'/home/work/trasc/keep{i}.json','w'))
    print(i,len(k),'pezzi', 'tagliati', round(sum(x[3] for x in l),1) if False else '', 'durata pulita',round(tot,1))
