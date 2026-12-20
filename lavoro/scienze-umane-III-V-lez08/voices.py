# -*- coding: utf-8 -*-
import os, json, subprocess, wave, struct
import contenuto as c, lib
LAV='/home/user/lav/'; VOX=LAV+'vox/'; PH=LAV+'wav/'
os.makedirs(VOX,exist_ok=True)
def pre(n,out): 
    out.append(n['v'])
    for lab,kids in n['g']:
        for k in kids: pre(k,out)
def merge(par):
    out=[]
    for t,tok in par:
        if tok.startswith(' ') or not out: out.append([float(t),tok.strip()])
        else: out[-1][1]+=tok
    return [(t,w) for t,w in out if w]
def lines(name):
    if name=='COPERTINA': return [c.COPERTINA_V]
    if name[0]=='A' and name[1:].isdigit(): return [s for _,s in c.APPROF[int(name[1:])][1]]
    if name[0]=='P' and name[1:].isdigit(): return [v for _,v in c.PILLOLE[int(name[1:])]]
    if name.startswith('M_'): o=[]; pre(c.MAPPE[name[2:]]['root'],o); return o
    if name=='GLOSS': return ["Glossario."]+[g[2] for g in c.GLOSSARIO]
    if name=='RIPASSO': return [c.RIPASSO_INTRO]+[t for _,t in c.RIPASSO.values()]
    if name=='VERIFICA': return [c.VERIFICA_V]
    if name=='COMPITI':
        nums=["Primo","Secondo","Terzo","Quarto"]
        return ["Compiti."]+[f"{nums[i]} compito. {t}" for i,t in enumerate(c.COMPITI)]+[c.COMPITI_FINE]
def silence_wav(path,d):
    n=int(48000*d); w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(b'\0\0'*n); w.close()
def info(name):
    """-> dict(path,dur,starts[],real)"""
    L=lines(name); nw=[len(l.split()) for l in L]; tot=sum(nw)
    real=VOX+name+'.wav'
    if os.path.exists(real):
        raw=real; real=LAV+'wav/proc_'+name+'.wav'
        if not os.path.exists(real):
            d0=lib.dur(raw)
            subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',f'loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st={d0-0.04:.3f}:d=0.04','-ar','48000','-ac','1',real],check=True)
        d=lib.dur(real); tj=LAV+'wav/tr_'+name+'.json'
        if not os.path.exists(tj):
            subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',real,LAV+'wav/tr_'+name],check=True,capture_output=True)
        T=json.load(open(tj)); T=T if isinstance(T,list) else T['segmenti']
        W=[p for s in T for p in merge(s['parole'])]
        starts=[];cum=0
        for n in nw:
            idx=min(len(W)-1,int(round(cum*len(W)/tot))); starts.append(float(W[idx][0])); cum+=n
        return dict(path=real,dur=d,starts=starts,real=True,lines=L,ntrans=len(W),nwords=tot)
    d=tot/2.55+0.6; ph=PH+'ph_'+name+'.wav'
    if not os.path.exists(ph): silence_wav(ph,d)
    starts=[];cum=0
    for n in nw: starts.append(0.25+cum/2.55); cum+=n
    return dict(path=ph,dur=d,starts=starts,real=False,lines=L)
