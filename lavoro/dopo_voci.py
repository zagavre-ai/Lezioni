# Dopo l'arrivo delle voci Kore (VOX/<NOME>.wav): trascrive ogni voce, la confronta col testo, ricava l'inizio di ogni frase,
# controlla i bordi (ultimi 50 ms < 0,03) e scrive VOX/<NOME>.sent.json + voci_controllo.md
import json,os,re,subprocess,sys,difflib,wave,numpy as np
from lezione import *
from scene import VJ
def norm(s): return re.sub(r"[^a-zà-ÿ0-9' ]"," ",s.lower()).split()
righe=['| voce | durata s | parole ok % | bordo ultimi 50 ms | note |','|---|---|---|---|---|']
for nome,fr_ in VJ.items():
    f=f'{VOX}/{nome}.wav'
    if not os.path.exists(f): righe.append(f'| {nome} | – | – | – | MANCA |'); continue
    out=f'{VOX}/{nome}_asr'
    if not os.path.exists(out+'.json'): subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',f,out],capture_output=True)
    tr=json.load(open(out+'.json'))
    par=[]
    for seg in tr:
        for t,tok in seg['parole']:
            if tok.startswith(' ') or not par: par.append([t,tok.strip()])
            else: par[-1][1]+=tok
    asr=[(t,w) for t,w in par if norm(w)]
    aw=[x for t,w in asr for x in norm(w)]; at=[t for t,w in asr for x in norm(w)]
    # parole attese per frase
    ew=[];fi=[]
    for i,s in enumerate(fr_):
        n=norm(s); ew+=n; fi+=[i]*len(n)
    sm=difflib.SequenceMatcher(None,ew,aw,autojunk=False); ok=sum(b.size for b in sm.get_matching_blocks())
    start={}
    for b in sm.get_matching_blocks():
        for k in range(b.size):
            i=fi[b.a+k]
            if i not in start: start[i]=at[b.b+k]
    ts=[];last=0
    for i in range(len(fr_)):
        last=start.get(i,last); ts.append(round(max(0,last-0.05),3))
    json.dump(ts,open(f'{VOX}/{nome}.sent.json','w'))
    w=wave.open(f); n=w.getnframes(); sr=w.getframerate(); x=np.frombuffer(w.readframes(n),np.int16).astype(float)/32768
    if w.getnchannels()>1: x=x.reshape(-1,w.getnchannels()).mean(1)
    e=np.abs(x[-int(0.05*sr):]).max(); b0=np.abs(x[:int(0.05*sr)]).max()
    mis=[ew[a:a+l] for a,_,l in [(0,0,0)]]
    diff=[ ' '.join(ew[i1:i2])+' → '+' '.join(aw[j1:j2]) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!='equal'][:3]
    righe.append(f'| {nome} | {n/sr:.1f} | {100*ok/max(1,len(ew)):.0f} | {e:.3f} (inizio {b0:.3f}) | {"; ".join(diff)[:120]} |')
open('voci_controllo.md','w').write('\n'.join(righe)+'\n'); print('\n'.join(righe))
