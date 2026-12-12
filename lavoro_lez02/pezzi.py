# -*- coding: utf-8 -*-
# Tagli del parlato della prof basati sull'ENERGIA reale (le sillabe della trascrizione hanno tempi approssimati).
import json, numpy as np
from core import fa, FPS
S=json.load(open('trasc.json')); S=S if isinstance(S,list) else S['segmenti']
X=np.load('x16.npy'); SR=16000
HOP=160; W=480
E=np.array([np.sqrt((X[i:i+W]**2).mean()) for i in range(0,len(X)-W,HOP)])   # un valore ogni 10 ms
THR=0.016
def runs_silenzio(minlen=0.2):
    sil=E<THR
    # ponte sulle brevi interruzioni (<60 ms) dentro un silenzio
    i=0;n=len(sil)
    while i<n:
        if not sil[i]:
            j=i
            while j<n and not sil[j]: j+=1
            if j-i<=5 and i>0 and j<n: sil[i:j]=True
            i=j
        else: i+=1
    out=[]; i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            if (j-i)*0.01>=minlen: out.append((i*0.01,j*0.01))
            i=j
        else: i+=1
    return out
RUNS=runs_silenzio(0.2)
def run_vicino(t,dopo=None):
    """pausa piu' vicina a t (contiene t o la piu' vicina)"""
    best=None
    for s,e in RUNS:
        d=0 if s<=t<=e else min(abs(s-t),abs(e-t))
        if best is None or d<best[0]: best=(d,s,e)
    return best
def first(i): return S[i]['parole'][0][0]
def last(i):  return S[i]['parole'][-1][0]
FILL={3,73,165,256,298}
def punct_vicino(t,w0=-1.5,w1=0.4):
    return any(abs(tt-t)<=2.0 and w.strip() in ('.','?','!') and -1.5<=tt-t<=0.4 for sg in S for tt,w in sg['parole'] if abs(tt-t)<=3)
def taglio_tra(s,e):
    ln=e-s
    if ln>=0.6: return fa(s+0.28),fa(e-0.15)
    return fa(s+ln*0.4),fa(e-ln*0.4)
PEZZI=[('D0',0,7,'INT'),('D1a',8,47,'T1'),('D1b',48,108,'T1'),('D2a',109,171,'T2'),('D2b',172,197,'T2'),('D3',197,248,'T3'),('D4a',249,269,'T4'),('D4b',270,299,'T4')]
G197=1768.0   # pausa tra "...4,85." e "L'azione invece con gli acidi"
def inizio_parlato(i): return S[i]['inizio']
def costruisci():
    out={}
    for nome,a,b,arg in PEZZI:
        # inizio
        if a==0: st=fa(max(0.2,first(0)-0.3))
        elif nome=='D3': d,s,e=run_vicino(G197); _,st=taglio_tra(s,e)
        else: d,s,e=run_vicino((S[a-1]['fine']+S[a]['inizio'])/2); _,st=taglio_tra(s,e)
        # fine
        if b==299: en=fa(S[299]['fine']+0.4)
        elif nome=='D2b': d,s,e=run_vicino(G197); en,_=taglio_tra(s,e)
        else: d,s,e=run_vicino((S[b]['fine']+S[b+1]['inizio'])/2); en,_=taglio_tra(s,e)
        # rimozioni interne dentro [st,en]
        rim=[]
        for s,e in RUNS:
            if s<=st or e>=en: continue
            ln=e-s
            if ln>1.2 and punct_vicino(s): rim.append((s+0.3,e-0.3,'pausa>1,2'))
            elif ln>2.5: rim.append((s+0.5,e-0.5,'pausa>2,5'))
        # filler: parole fuori dalla pausa -> togli dalla pausa che precede alla pausa che segue
        for f in sorted(FILL):
            t0,t1=first(f)-0.05,S[f]['fine']+0.05
            if not (st<t0 and t1<en): continue
            prev=[(s,e) for s,e in RUNS if e<=t0+0.12 and s<t0]; nxt=[(s,e) for s,e in RUNS if s>=t1-0.12 and e>t1]
            if not prev or not nxt: continue
            ps,pe=prev[-1]; ns,ne=nxt[0]
            rim=[r for r in rim if not (ps<=r[0]<=ne)]
            ml=lambda a,b:min(0.3,(b-a)*0.45)
            rim.append((ps+ml(ps,pe),ne-ml(ns,ne),'filler')) if (ne-ml(ns,ne))-(ps+ml(ps,pe))>0.5 else None
        rim.sort()
        iv=[]; cur=st
        for r0,r1,why in rim:
            iv.append((fa(cur),fa(r0))); cur=r1
        iv.append((fa(cur),en))
        iv=[(x,y) for x,y in iv if y-x>0.05]
        out[nome]={'st':st,'en':en,'iv':iv,'rim':[(round(a,2),round(b,2),w) for a,b,w in rim],'seg':(a,b),'arg':arg}
    return out
def mappa_tempo(iv):
    acc=0; tab=[]
    for a,b in iv: tab.append((a,b,acc)); acc+=b-a
    def f(t):
        for a,b,o in tab:
            if t<=b+1e-6:
                return o+max(0,t-a)
        return acc
    return f,acc
def en_taglio(t): 
    k=int(t*100); return float(E[max(0,k-3):k+4].max())
if __name__=='__main__':
    P=costruisci()
    for n,p in P.items():
        f,d=mappa_tempo(p['iv'])
        print(n,'src %.2f-%.2f'%(p['st'],p['en']),'durata %.1f'%d,'tagli interni',len(p['iv'])-1)
        for r in p['rim']: print('   rim',r)
        pts=[p['st'],p['en']]+[x for iv in p['iv'] for x in iv]
        print('   energia max ai tagli (±30ms): %.3f'%max(en_taglio(t) for t in pts))
    json.dump(P,open('pezzi.json','w'),indent=1)
