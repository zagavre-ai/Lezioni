import json,subprocess,numpy as np,sys,os
seg=json.load(open('/work/lez/trasc.json'))
O='/work/lez/orig.mp4'
if not os.path.exists('/work/lez/orig.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',O,'-vn','-ac','1','-ar','16000','/work/lez/orig.wav'],check=True)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/work/lez/orig.wav','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
H=160 # 10 ms
n=len(a)//H; rms=np.sqrt((a[:n*H].reshape(n,H)**2).mean(1))
floor=np.percentile(rms,10); thr=max(floor*3,0.004)
print('floor',floor,'thr',thr)
FR=1/30
def q(t): return round(round(t/FR)*FR,4)
# pezzi: (nome, seg_da, seg_a)
PEZZI=[('intro',0,1),('A1a',2,39),('A1b',40,71),('A2a',72,99),('A2b',100,176),('A3a',177,226),('A3b',227,230)]
def silrun(t0,t1):
    """tratto silenzioso piu lungo in [t0,t1]"""
    i0=int(t0*100); i1=int(t1*100); best=(0,None,None); cur=None
    for i in range(i0,min(i1,n)):
        if rms[i]<thr:
            if cur is None: cur=i
        else:
            if cur is not None and (i-cur)>best[0]: best=(i-cur,cur,i)
            cur=None
    if cur is not None and (i1-cur)>best[0]: best=(i1-cur,cur,i1)
    return best
out={}
for nome,a_,b_ in PEZZI:
    S=seg[a_:b_+1]
    start=q(max(0,S[0]['inizio']-0.15)); fin=q(S[-1]['fine']+0.1)
    # fine: non oltre l'inizio della frase successiva - 0.15
    if b_+1<len(seg): fin=min(fin,q(seg[b_+1]['inizio']-0.15))
    cuts=[]
    for k in range(len(S)-1):
        g0=S[k]['fine']; g1=S[k+1]['inizio']
        ln,s0,s1=silrun(g0-0.3,g1+0.3)
        if ln is not None and ln/100>1.2 and s0 is not None:
            c0=q(s0/100+0.3); c1=q(s1/100-0.3)
            if c1-c0>0.15: cuts.append((c0,c1))
    keep=[];p=start
    for c0,c1 in cuts: keep.append((p,c0)); p=c1
    keep.append((p,fin))
    dur=sum(e-s for s,e in keep)
    out[nome]=dict(start=start,fine=fin,keep=keep,dur=round(dur,3),tagli=len(cuts),risparmio=round((fin-start)-dur,2))
    print(nome,start,fin,'dur',round(dur,1),'tagli',len(cuts),'risparmio',out[nome]['risparmio'])
json.dump(out,open('pezzi.json','w'),indent=1)
