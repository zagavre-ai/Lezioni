# Estrae i pezzi della prof: intervalli nelle pause, pause lunghe 1.2->0.6 s, audio pulito, tondo ripulito (stessi intervalli).
import json, subprocess, numpy as np, os, sys
W='/home/user/w'; SRC=f'{W}/m/Lezione 12 - Cappotti.mp4'
SEG=json.load(open(f'{W}/tr.json'))
FPS=30
PIECES={ # nome:(primo,ultimo segmento)
 'INTRO':(0,1),'T1':(2,27),
 'T2a':(28,41),'T2b':(42,58),
 'T3a':(59,62),'T3b':(63,89),
 'T4a':(90,103),'T4b':(104,127),
 'T5a':(128,139),'T5b':(140,150),
 'T6a':(151,164),'T6b':(165,177),
 'FINE':(178,179)}
SKIP={'um','uh'}   # incespicamenti isolati
# audio mono 16k per energia
a=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
x=np.frombuffer(a,np.int16).astype(np.float32)/32768
def rms(t0,t1):
    s=x[int(t0*16000):int(t1*16000)]; return float(np.sqrt(np.mean(s**2))+1e-9) if len(s) else 1
def quiet(lo,hi,w=0.08):
    """centro della finestra di w secondi più silenziosa in [lo,hi]"""
    if hi-lo<=w: return (lo+hi)/2
    best=None
    t=lo
    while t+w<=hi+1e-9:
        r=rms(t,t+w)
        if best is None or r<best[0]: best=(r,t+w/2)
        t+=0.02
    return best[1]
fq=lambda t: round(t*FPS)/FPS
def last_word_end(i):
    p=SEG[i]['parole']; return SEG[i]['fine']
out={}
for name,(a0,a1) in PIECES.items():
    idx=[i for i in range(a0,a1+1) if SEG[i]['testo'].strip().strip('.').lower() not in SKIP]
    # inizio: 0.15 s prima della prima parola, ma nel punto più quieto della pausa precedente
    prev_end=SEG[a0-1]['fine'] if a0>0 else 0
    s0=SEG[idx[0]]['inizio']
    st=max(prev_end+0.05, s0-0.15) if s0-prev_end>0.2 else s0-0.05
    # intervalli: spezza dove la pausa tra segmenti consecutivi supera 1.2 s (o c'è un incespicamento tolto)
    iv=[]; cur=st; 
    for k in range(len(idx)-1):
        e=SEG[idx[k]]['fine']; s=SEG[idx[k+1]]['inizio']; g=s-e
        if g>1.2:
            # tengo 0.3 s dopo la fine e 0.3 s prima della frase che segue (0.6 s di pausa)
            c1=quiet(e+0.08,min(e+0.5,s-0.3)); c2=quiet(max(s-0.5,c1+0.1),s-0.12)
            c1=min(c1,e+0.35); 
            if c2-c1>0.5: iv.append((cur,c1)); cur=c2
    e_last=SEG[idx[-1]]['fine']; nxt=SEG[a1+1]['inizio'] if a1+1<len(SEG) else e_last+1
    en=quiet(e_last+0.1,min(e_last+0.6,nxt-0.15)) if nxt-e_last>0.3 else e_last+0.1
    iv.append((cur,en))
    iv=[(fq(a),fq(b)) for a,b in iv]
    # tempi dei segmenti nel pezzo
    t=0; mp=[]; 
    # mappa tempo originale -> tempo pezzo
    offs=[]; acc=0
    for a_,b_ in iv: offs.append((a_,b_,acc)); acc+=b_-a_
    def conv(tt):
        for a_,b_,o in offs:
            if a_-1e-6<=tt<=b_+1e-6: return o+tt-a_
        # in una pausa tagliata: porta al punto più vicino
        best=min(offs,key=lambda z:min(abs(tt-z[0]),abs(tt-z[1])))
        return best[2]+(0 if tt<best[0] else best[1]-best[0])
    segs=[{'i':i,'t0':round(conv(SEG[i]['inizio']),3),'t1':round(conv(SEG[i]['fine']),3),'testo':SEG[i]['testo'],'o0':SEG[i]['inizio'],'o1':SEG[i]['fine']} for i in idx]
    out[name]={'iv':iv,'dur':round(acc,3),'segs':segs}
    print(name,len(iv),'intervalli',round(acc,1),'s (orig',round(iv[-1][1]-iv[0][0],1),')')
json.dump(out,open('pezzi.json','w'),ensure_ascii=False,indent=1)
