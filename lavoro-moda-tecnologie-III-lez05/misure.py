import json, sys, wave, re, numpy as np
sys.path.insert(0,'.')
import build_prof as BP
R='/tmp/claude-0/s/025261202947/scratchpad/lez05'
TR=json.load(open('timeline_raw.json')); off=TR['off']
w=wave.open('mix.wav'); mix=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)[:,0].astype(np.float32)
orig=np.frombuffer(wave.open(f'{R}/prof_orig.wav').readframes(10**9),np.int16).astype(np.float32)
SR=48000
def timbro(x):
    F=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; f=np.fft.rfftfreq(len(x),1/SR); return 10*np.log10(F[f>4000].sum()/F[f>100].sum())
out={'timbro':[],'sync':[],'pezzi':[]}
seg=json.load(open(f'{R}/trasc.json'))
for pid,(i0,i1) in BP.PIECES.items():
    f0,f1,iv=BP.kept(pid); o=off[pid]/30; n=sum(b-a for a,b in iv)
    # timbro: 30 s centrali del pezzo (o tutto) nel finale vs stesso tratto sorgente
    L=min(30*SR,n*1600-SR); s0=int((n*1600-L)/2)
    # primo intervallo contiguo
    a,b=iv[0]; 
    seg_len=min((b-a)*1600,30*SR); st=a*1600+((b-a)*1600-seg_len)//2
    fin=mix[int(o*SR)+(st-a*1600): int(o*SR)+(st-a*1600)+seg_len]; org=orig[st:st+seg_len]
    out['timbro'].append((pid,round(timbro(org),1),round(timbro(fin),1)))
    # sync: xcorr su 3 punti (20 s) tra finale e originale
    for frac in (0.2,0.5,0.8):
        st2=a*1600+int((b-a)*1600*frac); ln=min(10*SR,(b-a)*1600-int((b-a)*1600*frac)-1)
        if ln<SR*2: continue
        x=orig[st2:st2+ln]; y=mix[int(o*SR)+(st2-a*1600):int(o*SR)+(st2-a*1600)+ln]
        N=2*ln; c=np.fft.irfft(np.fft.rfft(y,N)*np.conj(np.fft.rfft(x,N))); lag=np.argmax(np.concatenate([c[-500:],c[:500]]))-500
        out['sync'].append((pid,round(lag/SR,3)))
    i0_,i1_=i0,i1
    sa=seg[i0_]; sb=seg[i1_]
    pw=lambda s:[re.sub(r"\s+"," ",s['testo']).strip()]
    first=' '.join(sa['testo'].split()[:7]); last=' '.join(sb['testo'].split()[-8:])
    out['pezzi'].append((pid,round(o+ BP.pt(pid,BP.piece_edges(pid)[0]),2),round(o+BP.pt(pid,BP.piece_edges(pid)[1]),2),first,last, bool(re.search(r'[.?!]$',sb['testo'].strip()))))
json.dump(out,open('misure_prof.json','w'),ensure_ascii=False,indent=1)
print(out['timbro']); print(out['sync']); 
