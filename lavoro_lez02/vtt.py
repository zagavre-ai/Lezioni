# -*- coding: utf-8 -*-
import json, re, sys
import pezzi as PZ
import kore
FIX=[('Hawk','Hooke'),('Hawk','Hooke'),('polipeppetidica','polipeptidica'),('autaccensione','autoaccensione'),('sgrassaggio','sgrassatura'),('Mohair','Mohair'),('cashmire','Cashmere'),('Cashemere','Cashmere'),('Kashmir','Kashmir')]
def fmt(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60; return f'{h:02d}:{m:02d}:{s:06.3f}'
def sistema(x):
    for a,b in FIX: x=x.replace(a,b)
    return re.sub(r'\s+',' ',x).strip()
def cues(tl):
    st={n:s for n,s,d in tl}; T=json.load(open('trasc.json')); P=PZ.costruisci(); C=[]
    for n,p in P.items():
        if n not in st: continue
        f,dur=PZ.mappa_tempo(p['iv']); b0=st[n]
        for s in T:
            if s['inizio']>=p['st']-0.01 and s['fine']<=p['en']+0.3:
                # esclude i segmenti riempitivi scartati
                a=f(s['inizio']); b=f(s['fine'])
                if b-a<0.3: continue
                C.append((b0+a,b0+b,sistema(s['testo'])))
    # voci Kore: frasi (testi da testi_voci)
    TV=json.load(open('contenuti_cache.json'))
    mp={'COP':'INTRO1_R2','M1':'M1','M2':'M2','M3':'M3','M4':'M4','S1':'S1','S2':'S2','S3':'S3','S4':'S4','GL':'GL1','RF':'RF1','MF':'MF','A2':'A2_ARRICCIATURA','A3':'A3_SCALDA','A5':'A5_AUTOACCENSIONE','A6':'A6_FIBRE_NOBILI','VF':'V_VERIFICA','CO':'COMPITI'}
    off={'COP':0.8,'M1':0.6,'M2':0.6,'M3':0.6,'M4':0.6,'MF':0.6,'S1':3.0,'S2':3.0,'S3':3.0,'S4':3.0,'GL':1.0,'RF':1.0,'A2':1.0,'A3':1.0,'A5':1.0,'A6':1.0,'VF':1.0,'CO':0.6}
    for n,v in mp.items():
        if n not in st: continue
        w,D,s_,real=kore.prepara(v); fr=TV[v]
        for i,txt in enumerate(fr):
            a=st[n]+off[n]+s_[i]; b=st[n]+off[n]+(s_[i+1] if i+1<len(s_) else D)
            C.append((a,b-0.05,txt))
    C.sort(); return C
def scrivi(tl,out):
    C=cues(tl)
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for i,(a,b,t) in enumerate(C,1):
            f.write(f'{i}\n{fmt(a)} --> {fmt(b)}\n{t}\n\n')
    return len(C)
if __name__=='__main__':
    tl=json.load(open('out/timeline_raw.json')); print(scrivi(tl,sys.argv[1]))
