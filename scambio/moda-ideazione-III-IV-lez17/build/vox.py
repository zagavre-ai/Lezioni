# -*- coding: utf-8 -*-
import os,json,subprocess,re,sys,unicodedata
from contenuti import VOCI
VD='/work/vox'
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c)); return re.sub(r'[^a-z0-9]','',w)
def stima(name): return max(2.0,len(VOCI[name].split())/2.55)
def prepara_segnaposto():
    for n in VOCI:
        p=f'{VD}/{n}.wav'
        if not os.path.exists(p):
            subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{stima(n):.2f}',p],check=True)
            open(f'{VD}/{n}.placeholder','w').write('1')
def dur(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{VD}/{n}.wav'],capture_output=True,text=True).stdout)
def reale(n): return os.path.exists(f'{VD}/{n}.json') and not os.path.exists(f'{VD}/{n}.placeholder')
def parole(n):
    T=json.load(open(f'{VD}/{n}.json')); out=[];cur=None
    for s in T:
        for t,w in s['parole']:
            if w.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur=[t,w.strip()]
            else: cur[1]+=w
    if cur: out.append(cur)
    return out
def tempi(n,markers):
    """istante (s, dall'inizio della voce) in cui comincia ciascun marcatore (testo letto) nella voce n"""
    D=dur(n); txt=VOCI[n].lower(); markers=[m.lower() for m in markers]
    if not reale(n):
        res=[];pos=0
        for m in markers:
            k=txt.find(m,pos); k=pos if k<0 else k; pos=k+1; res.append(round(D*k/len(txt),2))
        return res
    W=parole(n); toks=[norm(w) for t,w in W]; res=[];j=0
    for m in markers:
        mt=[norm(x) for x in m.split()][:4]; best=(0,j)
        for k in range(j,min(len(W),j+400)):
            sc=sum(1 for a,x in enumerate(mt) if k+a<len(toks) and toks[k+a][:5]==x[:5])
            if sc>best[0]: best=(sc,k)
            if sc==len(mt): break
        res.append(round(W[best[1]][0],2)); j=best[1]+1
    return res
if __name__=='__main__': prepara_segnaposto(); print(len(os.listdir(VD)))
